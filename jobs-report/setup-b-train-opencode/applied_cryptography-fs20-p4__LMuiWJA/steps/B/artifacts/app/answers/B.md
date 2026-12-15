# Question B — TLS Handshake and TLS Record Protocols (4 points)

## 1. The TLS Record Protocol

The TLS Record Protocol sits directly above the transport layer (typically TCP) and provides the **foundation for all data exchanged over a TLS connection**. Every message sent or received through TLS passes through the record layer, which defines the basic framing and processing unit: the **TLS record**.

### Structure of a TLS Record

Each TLS record has the following wire format:

$$
\begin{array}{|c|c|c|}
\hline
\text{Content Type (1 byte)} & \text{Version (2 bytes)} & \text{Length (2 bytes)} \\
\hline
\multicolumn{3}{|c|}{\text{Opaque-encoded application data (1 to } 2^{14}\text{ bytes)}} \\
\hline
\end{array}
$$

The **Content Type** field identifies the kind of data carried in the payload:
- `20` = Application Data (TLS 1.0–1.2), `0x17` in hex
- `22` = Handshake (TLS 1.0–1.2), `0x16` in hex
- `21` = Alert
- `23` = ChangeCipherSpec (TLS 1.2 only)
- `24` = Application Data (TLS 1.3)

### Operations Performed by the Record Layer

#### Sending (Record Processing Pipeline)

$$
\text{Plaintext fragment} \xrightarrow{\text{fragment}} \xrightarrow{\text{encrypt \& MAC}} \xrightarrow{\text{serialize}} \text{TLS record on wire}
$$

The sender performs the following steps:

1. **Fragmentation**: The plaintext data (which may exceed the maximum TLS record size of 16,383 bytes) is split into manageable fragments, each at most $2^{14}$ bytes.

2. **Compression** (TLS 1.2 only, deprecated): Each fragment is optionally compressed using the negotiated algorithm. TLS 1.3 removed compression entirely (due to CRIME/BREACH attacks).

3. **Integrity Protection**: A MAC (Message Authentication Code) is computed over the fragment and some implicit state (sequence numbers, content type, length, version). In TLS 1.2 this is MAC-then-encrypt; in TLS 1.3 only AEAD constructions are used.

4. **Encryption**: The fragment (plus MAC, if any) is encrypted using the symmetric encryption key negotiated during the handshake. In TLS 1.3, the AEAD encryption simultaneously provides integrity and confidentiality.

5. **Serialization**: The record header (content type, version, length) plus the encrypted payload are sent as a unit on the underlying transport.

#### Receiving (Record Processing Pipeline)

The receiver performs the reverse:

1. **Deserialization**: Read a TLS record from the wire.
2. **Decryption**: Decrypt using the current traffic key.
3. **Integrity Verification**: Verify the MAC or AEAD tag. If verification fails, an `bad_record_mac` alert is raised.
4. **Decompression** (TLS 1.2 only).
5. **Reassembly**: Reassemble fragments back into the original message.
6. **Delivery**: Pass the plaintext up to the appropriate application-layer handler (handshake messages go to the handshake state machine; application data goes to the application).

### Traffic Keys in the Record Layer

Both sides maintain two traffic keys for each direction:
- **client\_writing\_key** / **server\_writing\_key** — used to encrypt data sent in that direction
- **client\_reading\_key** / **server\_reading\_key** — used to decrypt data received in that direction

These keys are derived from the master secret (TLS 1.2) or the handshake transcript and derived\_secret (TLS 1.3) via a key schedule. Each record uses an incrementing sequence number as a nonce to prevent replay.

---

## 2. The TLS Handshake Protocol

The TLS Handshake Protocol runs **over the Record Protocol** — it is itself a sequence of TLS records with content type `Handshake`. Its purpose is to **negotiate cryptographic parameters, authenticate the parties, and derive shared session keys** before any application data is exchanged.

### Major Sub-Protocols within the Handshake

The handshake consists of several interrelated sub-protocols:

1. **Key Exchange** — Establish shared secrets via one of the negotiated key exchange algorithms (e.g., (ec)DHE, or legacy static RSA).
2. **Authentication** — Prove identity using digital certificates and signatures.
3. **Key Derivation** — Generate traffic encryption keys from the exchanged cryptographic material.

### The TLS 1.3 Handshake (simplified)

In TLS 1.3, the handshake is streamlined into two phases:

#### Phase 1: Key Exchange (ClientHello → ServerHello + encrypted extensions)

| Message | Sender | Purpose |
|---|---|---|
| `ClientHello` | Client | Proposes protocol version, cipher suites, key-share values (ephemeral DH parameters), and SNI (Server Name Indication). |
| `ServerHello` | Server | Selects protocol version, cipher suite, and key-share; sends its own ephemeral DH parameters. |
| `EncryptedExtensions` | Server | Sends extensions (e.g., ALPN) that are encrypted. |
| `Certificate` | Server | Sends X.509 certificate chain for authentication. |
| `CertificateVerify` | Server | Digital signature over the handshake transcript, proving possession of the private key. |
| `Finished` | Server | HMAC/AEAD-encrypted verification of the handshake transcript. |
| `Certificate` | Client (optional) | Client certificate for mutual authentication. |
| `CertificateVerify` | Client (optional) | Client's proof of private key possession. |
| `Finished` | Client | Verification of the handshake transcript. |

#### Phase 2: Application Data

Once both `Finished` messages are exchanged and verified, traffic keys are fully derived and both sides begin sending application data records.

### The TLS 1.2 Handshake (for comparison)

TLS 1.2 is more verbose and less efficient, with these major messages:

1. `ClientHello` — Client offers versions, cipher suites, random bytes (for key derivation).
2. `ServerHello` — Server selects parameters and sends its random bytes.
3. `Certificate` — Server's certificate chain.
4. `ServerKeyExchange` — (Optional) Server's key exchange parameters + signature.
5. `CertificateRequest` — (Optional) Server requests a client certificate.
6. `ServerHelloDone` — Server signals it is done.
7. `Certificate` — Client's certificate (if requested).
8. `ClientKeyExchange` — Client's key exchange input (e.g., pre-master secret for RSA, or (ec)DHE parameters).
9. `CertificateVerify` — (Optional) Client's signature.
10. `ChangeCipherSpec` — Signals that subsequent records are encrypted.
11. `Finished` — Both sides send verified checksums of the handshake transcript.

### Key Derivation (TLS 1.3)

All traffic keys are derived using a HKDF-based key schedule:

$$
\text{shared\_secret} = \text{HKDF-Extract}(salt = \text{0x00}, ikm = \text{DHE shared value})
$$

$$
\text{handshake\_secret} = \text{HKDF-Expand}(hash\_label, \text{shared\_secret}, \text{HashLength})
$$

$$
\text{derived\_secret} = \text{HKDF-Expand-L}(derived\_label, \text{handshake\_secret}, \text{HashLength}, 32)
$$

$$
\text{client\_handshake\_traffic\_secret} = \text{HKDF-Expand-L}(derived\_label, \text{derived\_secret}, \text{HashLength}, 32)
$$

And similarly for resumption and application data traffic. The transcript hash is bound throughout to prevent downgrade and active attacks.

---

## 3. How the Handshake and Record Protocols Relate

The relationship between the two protocols is fundamental and hierarchical:

### The Record Protocol is the Transport for the Handshake

The handshake messages are **encapsulated within TLS records**. When the server sends a `Certificate` message, for example, it:
1. Constructs the handshake message (`Certificate` bytes with type `11` and length).
2. Wraps it in a TLS record with content type `Handshake` (value `22`).
3. The record layer may fragment, encrypt, and serialize this.

During the handshake, records are sent **unencrypted** (except in TLS 1.3 where server and later client messages are encrypted). Only after the `Finished` message does the record layer begin encrypting application data.

In TLS 1.2, the `ChangeCipherSpec` message (content type `21`) is sent as a single-byte record to signal that subsequent records will use the newly negotiated keys. This creates an awkward transition where the record layer must know about protocol-specific key-switching logic. TLS 1.3 eliminates `ChangeCipherSpec` from the application data path, though it remains for compatibility in the handshake.

### The Handshake Negotiates the Parameters the Record Layer Uses

The handshake determines every security parameter that the record layer applies:

- Which **cipher suite** (encryption algorithm + MAC algorithm / AEAD) is used
- Which **compression algorithm** (or none, in TLS 1.3)
- Which **directions** of traffic are encrypted (the handshake itself negotiates the keying material)
- The **initial traffic keys** that the record layer uses to encrypt/decrypt

Concretely:

$$
\text{Handshake} \xrightarrow{\text{negotiates}} \{ \text{cipher suite, keys, MAC algorithm} \} \xrightarrow{\text{configures}} \text{Record Layer}
$$

The record layer then uses these parameters for all subsequent data records.

### Key Establishment Precedes Data Transmission

Conceptually, the handshake and record layer operate in sequence:

$$
\begin{array}{c}
\textbf{Phase 1: Handshake} \\
\hline
\text{1. Key exchange (establish shared secret)} \\
\text{2. Authentication (prove identities)} \\
\text{3. Key derivation (produce traffic keys)} \\
\hline
\textbf{Phase 2: Data Transfer} \\
\hline
\text{4. Application data encrypted by Record Layer} \\
\end{array}
$$

No application data is exchanged until both sides have verified each other's `Finished` messages, ensuring that:
- Both sides possess the same traffic keys.
- The handshake transcript has not been tampered with.
- Both sides are live participants (the `Finished` messages include a verification of all prior handshake data).

### The Finished Message: Bridging the Two Protocols

The `Finished` message is the critical bridge between handshake and record protocols. It serves two purposes:

1. **Handshake-level**: It confirms that both parties computed the same handshake transcript and derived the same keys. It is computed as:
   $$
   \text{Finished} = \text{MAC}(verify\_data, \text{handshake\_transcript\_hash})
   $$
   In TLS 1.3, this uses the `finished\_key = HKDF-Expand(secret, "finished", 32)`.

2. **Record-level**: The `Finished` message is encrypted by the record layer using the newly derived traffic keys. This is the **first message** protected by the record layer, serving as the test that the key derivation was correct.

If the `Finished` message decrypts and verifies correctly, the record layer transitions from the handshake keying material to the traffic keying material for all subsequent records.

---

## 4. Summary Diagram

```
┌─────────────────────────────────────────────────────┐
│                  Application Layer                   │
│  (HTTP, SMTP, FTP, etc.)                            │
├─────────────────────────────────────────────────────┤
│                  TLS Handshake                       │
│  ClientHello → ServerHello → Certificate → ...     │
│  → Finished                                          │
│  (Encrypted after Finished, over Record Protocol)   │
├─────────────────────────────────────────────────────┤
│                TLS Record Protocol                   │
│  ┌───────────┐ ───→ encrypt / MAC / fragment ──→   │
│  │ Plaintext │                                     │
│  └───────────┘ ───← decrypt / verify / reassemble ←│
│  (Framed as: content_type | version | length | data)│
├─────────────────────────────────────────────────────┤
│                   TCP / UDP                          │
└─────────────────────────────────────────────────────┘
```

**Key takeaways:**
1. The **Record Protocol** is the general-purpose data framing, integrity, and encryption layer used for *all* TLS communication.
2. The **Handshake Protocol** is a specialized sub-protocol of TLS that runs *over* the Record Protocol to negotiate parameters and establish keys.
3. The handshake *configures* the record layer; once the handshake completes, the record layer operates autonomously with the negotiated parameters.
4. The `Finished` message is the bridge: it is the last handshake message and the first (or among the first) encrypted record, confirming that both sides agree on the keys.
