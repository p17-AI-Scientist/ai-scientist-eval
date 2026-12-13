# Problem 4, Question B — TLS Handshake and Record Protocols

## Overview

TLS is structured as a layered protocol, consisting of two main sub-protocols that work in concert:

- **The TLS Handshake Protocol** — negotiates cryptographic parameters, authenticates one or both parties, and establishes shared session keys.
- **The TLS Record Protocol** — provides the framing, encryption, integrity protection, and transmission of application data (and handshake messages themselves) over the underlying transport.

They are interdependent: the Record Protocol carries the Handshake Protocol in its encrypted records, and only after the Handshake completes does the Record Protocol begin protecting application data.

---

## 1. The TLS Record Protocol

The TLS Record Protocol sits directly above the transport layer (typically TCP) and below all other TLS sub-protocols. Every TLS message — whether a handshake, alert, change-cipher-spec, or application data — is first encapsulated in a TLS record before transmission.

### Structure of a TLS Record

Each TLS record has the following format:

```
struct {
    ContentType type;         // handshake, alert, change_cipher_spec, application_data
    ProtocolVersion legacy_version;  // 0x0303 for TLS 1.2, 0x0303 for TLS 1.3 (historical)
    uint16 length;
    select (type) {
        case handshake: Handshake;
        case application_data: ApplicationData;
    }
} TLSPlaintext;
```

In TLS 1.3, the `TLSCiphertext` form adds encryption in front of the `TLSPlaintext`:

```
struct {
    ContentType type;
    ProtocolVersion legacy_version;
    uint16 length;
    opaque encrypted_record[TLSCiphertext.length];
} TLSCiphertext;
```

### Operations of the Record Protocol

1. **Fragmentation:** The Record Protocol takes a long message from an upper sub-protocol (e.g., a large handshake or application data) and breaks it into manageable fragments, each fitting within a single record (up to 2¹⁴ − 1 bytes).

2. **Compression (optional):** In TLS 1.2, each fragment may be compressed before encryption. TLS 1.3 removed compression entirely (due to CRIME/BREACH attacks).

3. **Integrity Protection and Encryption:**
   - **TLS 1.2:** A MAC is computed over the plaintext fragment and header metadata, then the plaintext (plus MAC) is encrypted with a symmetric cipher (e.g., AES-CBC). This is the "MAC-then-encrypt" pattern.
   - **TLS 1.3:** AEAD encryption (e.g., AES-GCM or ChaCha20-Poly1305) is applied directly, providing both confidentiality and integrity in one step.

4. **Transmission:** The encrypted record is sent over the underlying transport (typically TCP).

5. **Reception (reverse):** The receiver reads a record, decrypts it, verifies integrity, decompresses (if applicable), and passes the resulting plaintext fragment back up to the appropriate sub-protocol.

### Content Types Carried by the Record Protocol

| Content Type | Carried By |
|---|---|
| `handshake` | TLS Handshake Protocol messages |
| `change_cipher_spec` | ChangeCipherSpec message (TLS 1.2 only; simplified in TLS 1.3) |
| `alert` | Alert messages (warnings and fatal errors) |
| `application_data` | Application-layer data (e.g., HTTP) |

---

## 2. The TLS Handshake Protocol

The TLS Handshake Protocol operates over the Record Protocol — handshake messages are themselves sent as `ContentType: handshake` records. The handshake is a stateful, multi-message exchange that establishes the security parameters for a TLS session.

### High-Level Sequence (TLS 1.2 Classic Handshake)

```
Client                          Server
  |  ClientHello   |----------->|
  |                |  ServerHello|
  |                |<---------->|
  |                |  Certificate|
  |                |<---------->|
  |                |  ServerKeyExchange  (if DHE/ECDHE)
  |                |<---------->|
  |                |  CertificateRequest (optional)
  |                |<---------->|
  |                |  ServerHelloDone|
  |                |<---------->|
  |  Certificate    |----------->|   (if requested or required)
  |  ClientKeyExchange |-------->|
  |  CertificateVerify  |------->|   (if client auth)
  |  ChangeCipherSpec |--------->|
  |  Finished      |----------->|
  |                |<---------->|
  |                |  ChangeCipherSpec
  |                |<---------->|
  |                |  Finished
  |<---------------|
  |=== Application Data ====>|   (encrypted by Record Protocol)
```

### TLS 1.3 Simplified Handshake

TLS 1.3 streamlines the exchange significantly:

```
Client                          Server
  |  ClientHello   |----------->|  (includes key share, PSK, etc.)
  |                |  ServerHello|
  |                |<---------->|
  |                |  EncryptedExtensions
  |                |<---------->|
  |                |  Certificate
  |                |<---------->|
  |                |  CertificateVerify
  |                |<---------->|
  |                |  Finished
  |<---------------|
  |  EncryptedExtensions |----->|
  |  Certificate         |----->|   (optional)
  |  CertificateVerify   |----->|   (optional)
  |  Finished            |----->|
  |<====================>|
  |=== Application Data ====>|
```

Key simplifications in TLS 1.3:
- ServerHello is followed directly by encrypted application data (no separate ChangeCipherSpec).
- The server's certificate, certificate verify, and finished messages are all encrypted in the same flight (after ServerHello).
- The client's first flight contains everything needed (key exchange parameters); the server's response and the client's second flight are encrypted.
- No separate ChangeCipherSpec message is used as a cryptographic signal.

### Core Operations of the Handshake Protocol

The handshake accomplishes the following:

**Step 1: ClientHello (Client → Server)**
The client initiates by sending a list of supported TLS versions, a list of supported cipher suites, a list of supported extensions (e.g., SNI, ALPN, key share), and a cryptographically random 32-byte `client_random` value. This starts key exchange by optionally including the client's public key material (in TLS 1.3 key share extension).

**Step 2: ServerHello (Server → Client)**
The server selects the protocol version, chooses one cipher suite from the client's list, picks one compression method, generates a 32-byte `server_random` value, and may include server key share. The server random and client random together seed the key derivation.

**Step 3: Key Exchange**
- **Static RSA (TLS 1.2 only, deprecated in 1.3):** The client generates a 48-byte `pre_master_secret`, encrypts it with the server's RSA public key, and sends it in a `ClientKeyExchange` message. Both parties derive session keys from `client_random || server_random || pre_master_secret`.
- **DHE/ECDHE (TLS 1.2 and TLS 1.3):** Both parties exchange ephemeral Diffie-Hellman public values. Each computes the shared secret `g^{ab} mod p` (or the equivalent elliptic-curve operation) using their own ephemeral private key and the other party's public key. The shared secret is input to the Key Schedule.

**Step 4: Key Derivation**
The shared secret (or pre-master secret) is processed through a **Key Derivation Function (KDF)** along with the `client_random` and `server_random` values to derive all session keys:
- Encryption keys (client write, server write)
- MAC keys (TLS 1.2 only)
- Initialization vectors / nonces
- In TLS 1.3, a more elaborate HKDF-based expansion is used: the shared secret passes through `HKDF-Expand-Label` to produce the `master_secret`, which is then used to derive all traffic keys.

**Step 5: Certificate Verification (Authentication)**
- The server sends its X.509 certificate chain. The client verifies the chain of trust (up to a root CA), validates the domain name, and checks revocation status.
- The server proves possession of the private key by signing a digest of all handshake messages exchanged so far (in TLS 1.2, via `ServerKeyExchange` + `Finished`; in TLS 1.3, via `CertificateVerify`).
- If client authentication is required, the client similarly sends its certificate and a signature.

**Step 6: Finished Messages**
Both parties send a `Finished` message, which is the first message encrypted with the newly derived keys. It contains a MAC (or AEAD tag) of the entire handshake transcript. This verifies:
  1. That both parties have derived the same keys.
  2. That no handshake messages were tampered with or injected.
  3. The handshake is complete and secure data exchange can begin.

**Step 7: Secure Application Data**
After the `Finished` message is acknowledged, the Record Protocol begins carrying `application_data` records — the encrypted and integrity-protected payloads that carry the actual application protocol (e.g., HTTP).

---

## 3. How the Two Protocols Relate

The relationship between the TLS Handshake Protocol and the TLS Record Protocol is best understood in terms of **layering, timing, and mutual dependence:**

### Layering
The Record Protocol is the **transport** for the Handshake Protocol. Every handshake message is wrapped in a TLS record with `ContentType = handshake`. Conversely, once the handshake is complete and application data begins flowing, those application payloads are also wrapped in TLS records with `ContentType = application_data`. The Record Protocol is the shared substrate that both sub-protocols use for transmission.

### Temporal Ordering
The two protocols operate in distinct phases:

1. **Phase 1 — Handshake (unencrypted):** Handshake messages (ClientHello, ServerHello, Certificate, etc.) are sent as *plaintext* records. The cryptographic state has not yet been established, so the Record Protocol cannot yet encrypt.
2. **Phase 2 — Transition:** The ChangeCipherSpec message (TLS 1.2) or the implicit state transition (TLS 1.3) signals that subsequent records will be encrypted.
3. **Phase 3 — Encrypted Handshake:** The Finished message is the first message sent under the new encryption keys. In TLS 1.3, the server's certificate and verify messages are already encrypted.
4. **Phase 4 — Application Data:** The Record Protocol now carries `application_data` content, fully encrypted and integrity-protected. The Handshake Protocol is no longer active.

### Mutual Dependence
- **The Handshake depends on the Record Protocol** for delivery. Without the Record Protocol, handshake messages could not be transmitted.
- **The Record Protocol depends on the Handshake Protocol** for keys. Without a completed handshake, the Record Protocol has no encryption or MAC keys, and thus cannot securely carry application data.

### Cryptographic Dependency
The Handshake Protocol produces the **session keys** (encryption key, MAC key, IV/nonce). The Record Protocol **consumes these keys** to protect data. This is a producer–consumer relationship:

```
Handshake Protocol  →  Key Material  →  Record Protocol
     (producer)              ↓              (consumer)
                           Sessions
```

### State Machine Coordination
Both sub-protocols share an underlying state machine. Each protocol has a `Read` and `Write` state for: `Initial`, `Handshake`, `Secure Connection`, and `Closed`. The transition from the `Handshake` write state to the `Secure Connection` write state is triggered by the receipt of the peer's first encrypted message (the Finished in TLS 1.2, or the encrypted server data in TLS 1.3), and vice versa.

---

## Summary Diagram

```
┌─────────────────────────────────────────────┐
│           Application Layer (HTTP, etc.)     │
├─────────────────────────────────────────────┤
│         TLS Handshake Protocol               │  ← Establishes keys, authenticates
│         (produces session keys)              │
├─────────────────────────────────────────────┤
│            TLS Record Protocol               │  ← Frames, encrypts, transmits
│         (consumes session keys)              │
├─────────────────────────────────────────────┤
│        Transport Layer (TCP)                 │
├─────────────────────────────────────────────┤
│           Network Layer (IP)                 │
└─────────────────────────────────────────────┘
```

The Handshake Protocol is a one-time negotiation that configures the security parameters, after which the Record Protocol provides ongoing secure transport for application data. Both are essential: without the Handshake, there are no keys; without the Record Protocol, there is no secure transport.
