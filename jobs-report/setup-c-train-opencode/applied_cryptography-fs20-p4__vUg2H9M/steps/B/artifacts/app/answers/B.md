# Problem 4B — TLS Handshake Protocol and TLS Record Protocol

## 1. High-Level Overview

TLS operates as a two-layer protocol suite stacked above a reliable transport protocol (typically TCP):

```
Application Data ────────────────────────────┐
                                              ▼
                                       ┌──────────────┐
                                   ┌──▶│  Record      │──▶ Transport (e.g. TCP)
                                   │   │  Protocol    │
                                   │   └──────────────┘
                                   │
                                   │   ┌──────────────┐
                                   └──▶│  Handshake   │──▶ Transport (e.g. TCP)
                                       │  Protocol    │
                                       └──────────────┘
```

The **Handshake Protocol** runs first to establish the cryptographic context. The **Record Protocol** then operates on every layer of the TLS stack, protecting all subsequent data—including the handshake messages themselves once keys are established.

---

## 2. The TLS Handshake Protocol

### 2.1 Purpose

The Handshake Protocol negotiates and establishes the cryptographic parameters for a secure session. Its primary objectives are:

1. **Negotiate protocol version** and select cipher suites.
2. **Authenticate** the server (and optionally the client) using X.509 certificates.
3. **Establish shared secret material** (pre-master secret) through key exchange.
4. **Derive session keys** for the Record Protocol.
5. **Verify handshake integrity** to prevent man-in-the-middle and downgrade attacks.

### 2.2 Core Operations

#### Step 1 — ClientHello (Client → Server)

The client initiates the handshake by sending a `ClientHello` message containing:
- The highest TLS version it supports and a list of acceptable versions (TLS 1.3: `supported_versions` extension).
- A cryptographically random 32-byte value (`random`, 28 bytes in TLS 1.0–1.1; 32 bytes in TLS 1.2–1.3).
- A list of **cipher suites** it supports (each cipher suite specifies a key exchange algorithm, a bulk encryption algorithm, and a MAC/hash algorithm).
- A list of **extensions** (e.g., `server_name`/SNI, `supported_groups` for elliptic curves, `signature_algorithms`, `key_share` for ECDHE).

#### Step 2 — ServerHello (Server → Client)

The server responds with a `ServerHello` message selecting:
- The **protocol version** to use.
- Its own **32-byte random value**.
- The **cipher suite** and **compression method** from the client's offers.
- Relevant **extensions** (e.g., `renegotiation_info` in TLS 1.2; `key_share`, `supported_versions` in TLS 1.3).

#### Step 3 — Certificate Exchange

The server sends its **certificate chain** (`Certificate` message):
- An end-entity certificate for the server.
- One or more intermediate CA certificates.
- The chain is validated by the client against its trust store (roots of trusted CAs).

In TLS 1.3, these certificates are sent in a single compressed `Certificate` message (the protocol compresses the DER encoding of each certificate). In TLS 1.2, each certificate was sent in a separate message.

If **client authentication** is required, the server sends a `CertificateRequest` message listing acceptable certificate types and signature algorithms, then the client sends its `Certificate` in response.

#### Step 4 — Key Exchange

The server (and client, if authenticated) prove possession of the private key corresponding to the certificate, and the shared secret is established:

**TLS 1.2 — Common key exchange methods:**
- **RSA key exchange:** The client generates a pre-master secret, encrypts it with the server's public key (from the certificate), and sends it in a `ClientKeyExchange` message. Both parties derive the master secret from the pre-master secret and the two random values.
- **DHE/ECDHE:** Both parties exchange ephemeral public values. The shared secret is the Diffie-Hellman output. In TLS 1.2, the server includes its ephemeral public key in `ServerKeyExchange` (signed with its long-term private key for authentication).

**TLS 1.3 — Streamlined key exchange:**
- The client sends its **ephemeral key share** (`key_share` extension) in `ClientHello`.
- The server sends its **ephemeral key share** in `ServerHello`.
- The shared secret is computed from the ephemeral Diffie-Hellman exchange.
- This reduces the handshake to a single round trip (0-RTT or 1-RTT).

#### Step 5 — Server Key Confirmation

**TLS 1.2:** The server sends a `ChangeCipherSpec` message (a legacy signal, now a single-byte no-op) followed by an encrypted `Finished` message. The `Finished` message is a MAC (in TLS 1.2) or an AEAD-encrypted hash (in TLS 1.3) of the entire handshake transcript, proving the server has computed keys consistently.

**TLS 1.3:** The server sends `EncryptedExtensions` (encrypted immediately after the first key exchange), then `CertificateVerify` (signing the transcript to prove certificate ownership), then `Finished` (encrypted). The `CertificateVerify` message is a clear improvement over TLS 1.2, where the `ServerKeyExchange` signature served both authentication and key confirmation roles.

#### Step 6 — Client Key Confirmation

**TLS 1.2:** The client sends `ChangeCipherSpec` followed by an encrypted `Finished`.

**TLS 1.3:** The client sends `Finished` (encrypted). Client authentication (if required) involves the client sending `CertificateVerify` before `Finished`.

#### Step 7 — Application Data

Once both parties have verified each other's `Finished` messages, the handshake is complete. Application data can now be transmitted through the Record Protocol, encrypted with the derived keys.

### 2.3 Key Derivation (TLS 1.3 vs TLS 1.2)

**TLS 1.2 key derivation (HKDF-like):**
```
pre_master_secret = key_exchange(client_random, server_random, ...)
master_secret = PRF(pre_master_secret, "master secret", client_random || server_random)
key_block = PRF(master_secret, "key expansion", client_random || server_random)
  → client_write_MAC_key
  → server_write_MAC_key
  → client_write_key
  → server_write_key
  → client_write_IV
  → server_write_IV
```

**TLS 1.3 key derivation (HKDF-based):**
```
HKDF-Expand-Label(Secret, Label, Hash = "") → Transient Key
HKDF-Extract(Nonce = "", Key) → Base Key
  → Early Secret
  → Derived Secret
  → Handshake Secret
  → Master Secret
  → Traffic Secret (client and server, for 1-RTT data)
```

The key schedule in TLS 1.3 is layered and modular, producing separate keys for handshake traffic, application data, and early data (0-RTT).

### 2.4 0-RTT and 1-RTT Handshakes (TLS 1.3)

TLS 1.3 supports **resumption** via session tickets or Pre-Shared Keys (PSKs):
- **0-RTT:** Returning clients can send application data immediately in the `ClientHello` (early data), using keys derived from the resumed PSK. This is subject to replay attacks and is limited to safe/idempotent methods.
- **1-RTT:** A full handshake where the client includes its `key_share` in `ClientHello` and the server responds with its `key_share` in `ServerHello`, completing in one round trip.

---

## 3. The TLS Record Protocol

### 3.1 Purpose

The Record Protocol is the lower-layer service that provides the Handshake Protocol (and application data) with a secure channel. Its responsibilities are:

1. **Fragmentation:** Divide large messages into manageable TLS records (maximum 16 KB per record, though implementations may handle larger messages by splitting them).
2. **Compression:** Apply a compression algorithm (deprecated in TLS 1.3; CRIME/BREACH attacks motivated its removal).
3. **Integrity protection and encryption:** Apply a MAC (TLS 1.2) or AEAD encryption (TLS 1.3) to each record.
4. **Transmission:** Wrap the processed data in a TLS record header and hand it to the underlying transport.
5. **Reception:** On the receiving side, perform the reverse operations — validate integrity, decrypt, decompress, and reassemble.

### 3.2 Record Format

Each TLS record consists of:

```
Structure {
    ContentType type;       // handshake(22), application_data(23), alert(21),
                            // change_cipher_spec(20) [TLS 1.2 only]
    ProtocolVersion version;
    uint16 length;
    select (type) {
        case handshake:      Handshake;
        case application_data: TLSCiphertext;
        case alert:          Alert;
    };
};
```

The `ContentType` field identifies the type of the encapsulated payload:
- **Handshake (22):** Carries handshake protocol messages (`ClientHello`, `ServerHello`, `Certificate`, `Finished`, etc.).
- **Application Data (23):** Carries encrypted application-layer data (HTTP, SMTP, etc.).
- **Alert (21):** Carries alert messages (warning or fatal, with specific error codes).
- **Change Cipher Spec (20):** TLS 1.2 only; signals that subsequent records will be encrypted with newly negotiated keys.

### 3.3 Operations — Sending

1. **Fragmentation:** A message (e.g., a `ClientHello` handshake message) is split into fragments, each smaller than 2^14 bytes.
2. **Compression:** (TLS 1.2 only) Data is optionally compressed. TLS 1.3 removed compression entirely.
3. **Computing the MAC (TLS 1.2):** An HMAC is computed over the compressed data and the record's sequence number.
4. **Encryption:** The (optionally compressed + MAC'd) data is encrypted. In TLS 1.2, encryption is separate from the MAC. In TLS 1.3, AEAD encryption (AES-GCM or ChaCha20-Poly1305) provides both confidentiality and integrity simultaneously.
5. **Record framing:** A record header is prepended, and the complete record is handed to TCP.

**TLS 1.2 record protection (TLS 1.2 with CBC, the default before RFC 7366):**
```
TLSCiphertext.length = length_of_plaintext + padding_length + 1
TLSCiphertext.record = IV | encrypted(padding + plaintext | MAC)
```

**TLS 1.2+ with AEAD (TLS 1.2 after RFC 7366, TLS 1.3 default):**
```
TLSCiphertext.length = length_of_plaintext + AEAD_tag_length
TLSCiphertext.record = nonce | AEAD_encrypted(plaintext)
```

The **AEAD nonce** is derived from the per-connection sequence number and a fixed IV, ensuring that the same key is never used to encrypt the same plaintext twice.

### 3.4 Operations — Receiving

1. **Read the record header** and validate the `length` field.
2. **Decrypt** the record payload.
3. **Verify integrity:** Check the MAC (TLS 1.2) or AEAD tag (TLS 1.3). If verification fails, a `bad_record_mac` alert is sent and the connection is terminated.
4. **Decompress** (TLS 1.2 only).
5. **Reassemble fragments** into the original message.
6. **Dispatch** the message to the appropriate upper-layer protocol (Handshake Protocol or application).

### 3.5 Sequence Numbers and Replay Protection

Each connection maintains a **monotonic 64-bit sequence number** per cryptographic key. The sequence number:
- Is initialized to 0 when the key is established.
- Increments by 1 for every record sent or received with that key.
- Is fed into the MAC computation (TLS 1.2) or used as part of the AEAD nonce (TLS 1.3).
- Guarantees that duplicate or out-of-order records are detected and rejected.

In TLS 1.3, when keys are renegotiated (e.g., after an initial 0-RTT data exchange), new keys with sequence numbers reset to 0 are derived.

---

## 4. How the Handshake and Record Protocols Relate

### 4.1 Temporal Relationship: Handshake Precedes Record Use

The Handshake Protocol runs before any application data flows through the Record Protocol. The handshake establishes the cryptographic state (keys, algorithms, parameters) that the Record Protocol then uses to protect subsequent traffic. This is the fundamental client-server interaction model:

```
Client                         Server
  │──── ClientHello ────────────▶│
  │◀─── ServerHello ────────────│
  │◀─── Certificate ────────────│
  │◀─── ServerKeyExchange ──────│  (if applicable)
  │◀─── CertificateRequest ─────│  (optional)
  │◀─── ServerHelloDone ────────│  (TLS 1.2 only)
  │──── Certificate ───────────▶│  (client auth, optional)
  │──── ClientKeyExchange ──────▶│
  │──── CertificateVerify ──────▶│  (client auth, optional)
  │──── ChangeCipherSpec ──────▶│  (TLS 1.2)
  │──── Finished ──────────────▶│
  │◀─── ChangeCipherSpec ───────│  (TLS 1.2)
  │◀─── Finished ───────────────│
  │══════ Handshake Complete ════│
  │──── ChangeCipherSpec ──────▶│  (TLS 1.2)
  │◀─── Application Data ───────│  (encrypted via Record Protocol)
  │──── Application Data ──────▶│
```

### 4.2 Handshake Messages Are Also Encrypted (TLS 1.3)

In **TLS 1.2**, handshake messages are sent in **plaintext** (unencrypted) through the Record Protocol. Only the `Finished` message of each side is encrypted. This means the full handshake transcript — including certificates — is exposed to passive eavesdroppers. Server name (SNI) is sent in cleartext, enabling surveillance of which servers clients connect to.

In **TLS 1.3**, the handshake is largely **encrypted** after the first key exchange. `EncryptedExtensions`, `Certificate`, `CertificateVerify`, and the second `Finished` are all encrypted with handshake traffic keys. This improves privacy by preventing third parties from reading the certificate chain and server-identity information. However, `ClientHello` and `ServerHello` (including the `supported_versions` and `key_share` extensions) remain unencrypted because they are needed by the receiving party to derive keys.

### 4.3 Keys Flow from Handshake to Record Protocol

The Handshake Protocol computes the **master secret** (TLS 1.2) or **shared secret** (TLS 1.3), which is then expanded into all the keys used by the Record Protocol:

- **Write/read encryption keys** for bulk encryption.
- **Write/read MAC keys** (TLS 1.2 only; MAC is embedded in AEAD in TLS 1.3).
- **Write/read initialization vectors / nonces** (derived from the handshake in TLS 1.2; in TLS 1.3, the per-record nonce is the record sequence number combined with the fixed IV).

The Record Protocol's `select (type)` determines which keys and algorithms are used to process a given record.

### 4.4 The Finished Message: The Bridge Between Protocols

The `Finished` message serves as the critical interface between the two protocols:

1. It is the **first encrypted record** sent after the handshake (in TLS 1.2), signaling to the peer that all subsequent handshake messages and application data will be encrypted.
2. It contains a **cryptographic checksum** (MAC in TLS 1.2, AEAD-encrypted hash in TLS 1.3) of the entire handshake transcript. This verifies that:
   - The handshake was not tampered with by an active attacker.
   - Both parties computed the same keys.
   - No downgrade or MITM attack occurred.

After successful `Finished` verification, both parties transition the Record Protocol to use the application data keys, and encrypted application data exchange begins.

### 4.5 Inter-Protocol Dependencies

| Dependency | Description |
|------------|-------------|
| Record → Handshake | The Handshake Protocol messages are encapsulated as TLS records of ContentType=22. They travel over the transport (TCP) as regular TLS records. |
| Handshake → Record | The Handshake Protocol derives the keys that the Record Protocol uses for encryption and MAC. |
| Record → Handshake (TLS 1.3) | After the first key exchange, remaining handshake messages are encrypted by the Record Protocol using handshake traffic keys. |
| Alert records | Both protocols use TLS `Alert` records (ContentType=21) to communicate errors and close connections. |

### 4.6 Connection Lifecycle Summary

1. **TCP connection established** between client and server.
2. **Handshake Protocol** exchanges messages (as TLS records) to negotiate parameters and establish keys.
3. **Finished messages** verify handshake integrity and trigger transition to encrypted application data.
4. **Record Protocol** encrypts and transports all subsequent application data.
5. **Alert records** (via the Record Protocol) are used to signal warnings, errors, or graceful closure.
6. On connection close, both sides exchange `close_notify` alerts, and the underlying TCP connection is terminated.

---

## 5. Summary

The TLS Handshake Protocol and Record Protocol are deeply intertwined:

- The **Handshake Protocol** is the *key management and authentication* subsystem — it runs first, negotiates parameters, authenticates peers, and derives session keys.
- The **Record Protocol** is the *data transport and protection* subsystem — it operates on every layer of the TLS stack, providing confidentiality and integrity for all messages, including handshake messages (in TLS 1.3, after encryption is established).
- Their relationship is **sequential and causal**: the Handshake Protocol establishes the cryptographic state that the Record Protocol consumes, and the Record Protocol provides the secure transport that carries both handshake messages and application data.
