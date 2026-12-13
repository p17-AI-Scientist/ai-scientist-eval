# Problem 4B — TLS Handshake Protocol and TLS Record Protocol

## 1. The TLS Record Protocol

The TLS Record Protocol is the **lowest layer** of the TLS stack. It is responsible for encapsulating, protecting, and transmitting all data between two communicating peers. Every message sent or received over a TLS connection — including handshake messages, alerts, and application data — is carried inside a TLS record.

### High-level operations of a TLS record

For **each outgoing record**, the Record Protocol performs the following steps:

1. **Content-type classification.** Every record begins with a 1-byte Content Type field that identifies the kind of message it carries. The standard content types are:
   - **ChangeCipherSpec** (deprecated in TLS 1.3, used in TLS 1.2 and earlier) — signals that the sender has finished the handshake and subsequent records will be encrypted.
   - **Alert** — conveys warnings (e.g., `close_notify`) or fatal errors (e.g., `bad_record_mac`, `handshake_failure`).
   - **Handshake** — carries handshake protocol messages (ClientHello, ServerHello, Certificate, ServerKeyExchange, etc.).
   - **Application Data** — carries the user's actual application-layer data (e.g., HTTP).

2. **Fragmentation.** Large messages are split into TLS-level fragments, each of which must not exceed 2¹⁴ − 1 bytes (16 KB). This is a deliberate design choice to limit the size of block-cipher plaintexts and to allow interleaving of different message types.

3. **Compression (TLS 1.2 and earlier).** In TLS 1.2 and below, an optional compression algorithm is applied to the fragment. (This was removed in TLS 1.3 due to the CRIME/BREACH attacks.)

4. **MAC / AEAD authentication tag computation.** In TLS 1.2 and earlier, a MAC (HMAC) is computed over the record header and plaintext, and appended to the record. In TLS 1.3, AEAD cipher suites (e.g., AES-GCM, ChaCha20-Poly1305) provide authenticated encryption, combining confidentiality and integrity in a single operation.

5. **Encryption.** The plaintext (possibly compressed) with its MAC or AEAD tag is encrypted using the symmetric cipher and keys negotiated during the handshake.

6. **Record header assembly.** The record is wrapped with a header consisting of:
   - Content Type (1 byte)
   - Protocol Version (2 bytes)
   - Length (2 bytes, in bytes)

7. **Transmission.** The resulting byte string is sent over the underlying transport (typically TCP).

For **incoming records**, the Record Protocol performs these operations in reverse: it reads the header, optionally decompresses (TLS 1.2), decrypts, verifies the MAC / AEAD tag, checks the sequence number for replay, and delivers the payload to the appropriate higher-layer protocol handler.

---

## 2. The TLS Handshake Protocol

The TLS Handshake Protocol is a **higher-layer protocol** that runs on top of the Record Protocol. Its purpose is to negotiate all cryptographic parameters required before any application data can be exchanged. It operates in two conceptual phases:

### Phase 1 — Negotiation and Identity Exchange

The handshake is initiated by the **ClientHello** message, which the client sends first. The relevant handshake messages in order are:

1. **ClientHello** — The client proposes:
   - A list of supported TLS versions.
   - A list of supported cipher suites (combinations of key-exchange, authentication, bulk encryption, and MAC algorithms).
   - A list of supported compression methods.
   - A 32-byte random value (`ClientHello.random`).
   - Optional extensions (e.g., Server Name Indication / SNI, Supported Groups, Key Share).

2. **ServerHello** — The server responds with:
   - The chosen TLS version (or the closest supported version).
   - The selected cipher suite.
   - The chosen compression method (if applicable).
   - A 32-byte random value (`ServerHello.random`).
   - Optional extensions (e.g., Key Share, Supported Groups).

3. **Server's identity and key-exchange material.** Depending on the cipher suite, the server sends one or more of:
   - **Certificate** — The server's X.509 certificate chain (for server authentication).
   - **ServerKeyExchange** (TLS 1.2) or **EncryptedExtensions** / **KeyUpdate** (TLS 1.3) — Additional key-exchange parameters (e.g., ECDHE parameters, DHE public value) and a signature over the handshake transcript.
   - **CertificateRequest** (optional) — A request for client authentication via certificate.

4. **Client authentication (optional).** If requested:
   - **Certificate** — The client's X.509 certificate chain.
   - **CertificateVerify** (TLS 1.3) or **ClientKeyExchange** (TLS 1.2) — The client proves possession of its private key.

5. **ChangeCipherSpec** (TLS 1.2 and earlier) — A separate 1-byte protocol that signals the sender wishes to switch to the freshly negotiated keys. (In TLS 1.3 this is obsolete; the switch is implicit.)

### Phase 2 — Key Derivation and Confirmation

After the identity exchange and key-material transfer, both sides derive the session's master secret and per-record keys using a **key-derivation function** (TLS 1.3 uses HKDF; TLS 1.2 uses the PRF with both client and server random values).

6. **Finished messages** — Both sides send a `Finished` message, which is a keyed MAC (TLS 1.3: `verify_data` / `Finished` with HKDF-based key) over the entire handshake transcript. This confirms:
   - That the handshake was not tampered with.
   - That both sides have derived the same keys.
   - The point at which the secure channel is fully established.

### Complete message flow (TLS 1.2, full handshake, ECDHE + RSA)

```
Client                                          Server
  |              ClientHello                >
  |              ServerHello                 <
  |              Certificate                 <
  |              ServerKeyExchange           <
  |              CertificateRequest          < (optional)
  |              ServerHelloDone             <
  |              Certificate                 > (optional)
  |              ClientKeyExchange           >
  |              CertificateVerify           > (optional)
  |              ChangeCipherSpec            >
  |              Finished                    >
  |              ChangeCipherSpec            <
  |              Finished                    <
```

---

## 3. How the Handshake and Record Protocols Relate

The relationship between the two protocols can be summarized in three key points:

### (a) The Record Protocol is the transport layer for the Handshake Protocol

The TLS Handshake Protocol has **no independent network transport**. Every handshake message is carried as a TLS record with **Content Type = Handshake**. The Record Protocol provides:
- Fragmentation and reassembly of handshake messages (since handshake messages can be very large, e.g., a server certificate chain).
- Sequence numbers, so that handshake message ordering is preserved.
- (During the handshake itself, records carrying handshake messages are sent in **plaintext**, because keys do not yet exist.)

### (b) The Handshake Protocol creates the keys used by the Record Protocol

The Record Protocol can only provide confidentiality and integrity once it has symmetric keys. The Handshake Protocol's core job is to:
1. Exchange enough public-key material and random values to compute a **shared secret** (via Diffie-Hellman / ECDHE key agreement, or via RSA key transport).
2. Derive **per-record keys** (encryption key, MAC key, IVs) using the agreed-upon PRF / HKDF.
3. Agree on the **cipher suite** and protocol version that the Record Protocol must use for subsequent records.

Without the Handshake Protocol, the Record Protocol would have no keys, no algorithm parameters, and no authenticated identity — it could only send records in the clear.

### (c) After the handshake completes, the Record Protocol operates independently on application data

Once the `Finished` messages are exchanged and the ChangeCipherSpec (in TLS 1.2) takes effect:
- The Record Protocol begins encrypting and authenticating all subsequent records.
- The Handshake Protocol ceases operation (or is invoked only for rehandshake / session resumption).
- Application data flows as records with Content Type = Application Data, fully protected by the keys established by the Handshake Protocol.

### Visual summary

```
 ┌─────────────────────────────────────────────┐
 │         Application Layer (e.g., HTTP)       │
 ├─────────────────────────────────────────────┤
 │       TLS Handshake Protocol                 │  ← Negotiates parameters,
 │       (carried as Content-Type=Handshake     │    authenticates peers,
 │        records in plaintext during exchange) │    and derives session keys.
 ├─────────────────────────────────────────────┤
 │         TLS Record Protocol                  │  ← Encapsulates, encrypts,
 │       (carries: Handshake, Alert,            │    authenticates, and
 │        ChangeCipherSpec, Application Data)   │    transports all records.
 ├─────────────────────────────────────────────┤
 │              TCP / UDP                       │
 └─────────────────────────────────────────────┘
```

In essence, the **Handshake Protocol is bootstrapping** — it establishes trust and keys — and the **Record Protocol is the steady-state carrier** — it uses those keys to protect all subsequent communication.
