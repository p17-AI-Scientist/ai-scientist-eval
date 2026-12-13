# Problem 4 — Question B: TLS Handshake and TLS Record Protocols

TLS is built from a **layered protocol architecture** consisting primarily of two sub-protocols that operate in tandem: the **TLS Record Protocol** (the foundation) and the **TLS Handshake Protocol** (the control plane built on top of it). They relate to one another in a client-server, chicken-and-egg manner: the Record Protocol provides the secure transport that the Handshake Protocol relies on to negotiate a secure session, and once the Handshake Protocol completes, the Record Protocol uses the negotiated parameters to protect all subsequent application data.

---

## 1. The TLS Record Protocol

The TLS Record Protocol is the **lowest-level sub-protocol** in the TLS stack. It provides a lightweight, generic framing service for transporting TLS messages between two communicating parties. Every TLS sub-protocol — including the Handshake, Alert, ChangeCipherSpec (TLS 1.2 and earlier), and Application Data protocols — is carried as a record over the Record Protocol.

### Structure of a TLS Record

Each TLS record has the following fixed header format (5 bytes for TLS 1.2, 6 bytes for TLS 1.3 with an additional explicit nonce/IV encoding):

| Field | Size | Description |
|-------|------|-------------|
| ContentType | 1 byte | Identifies the record's sub-protocol (Handshake, Alert, Application Data, ChangeCipherSpec, etc.) |
| Version | 2 bytes | Protocol version of the record contents (not the TLS version itself) |
| Length | 2 bytes (3 bytes in TLS 1.3) | Length of the subsequent plaintext data (TLS 1.2) or ciphertext (TLS 1.3) |

After the header, the record carries either:
- **Plaintext** (before encryption, TLS 1.2 and earlier) or
- **Ciphertext** (after encryption, TLS 1.3) or AEAD tag.

### Operations of the Record Protocol (Writing Side)

When application data is sent, the Record Protocol performs the following steps for each record:

1. **Content segmentation:** Application data (potentially large) is split into manageable fragments of up to 2<sup>16</sup> − 1 = 65,535 bytes each.

2. **Compression (historical):** In TLS 1.2 and earlier, the plaintext was optionally compressed (this step was disabled in TLS 1.3 due to CRIME/BREACH attacks).

3. **Computation of MAC (TLS 1.2) or AEAD encryption (TLS 1.3):**
   - **TLS 1.2 (MAC-then-Encrypt):** A Message Authentication Code (HMAC) is computed over the compressed plaintext and a sequence number. The plaintext (compressed or not) and its HMAC form the "plaintext record." This is then encrypted using a symmetric cipher in CBC or stream mode.
   - **TLS 1.3:** AEAD encryption (e.g., AES-GCM or ChaCha20-Poly1305) is applied to the plaintext. The AEAD output includes both ciphertext and a 16-byte authentication tag. The authentication tag authenticates both the plaintext and the sequence number.

4. **Sequence number tracking:** Each direction (client-to-server and server-to-client) maintains a separate, monotonically increasing record sequence number (starting at 0). This sequence number is used in the MAC or AEAD computation, preventing replay attacks at the record level.

5. **Transmission:** The resulting record (header + ciphertext/tag) is written to the underlying transport (typically TCP).

### Operations of the Record Protocol (Reading Side)

On receipt, the Record Protocol performs the reverse:

1. **Read header:** Parse ContentType, Version, and Length from the first 5 (or 6) bytes.
2. **Read body:** Read exactly `Length` bytes of record content.
3. **Decryption/MAC verification:**
   - **TLS 1.2:** Decrypt the ciphertext using the negotiated symmetric cipher, then verify the MAC over the decrypted plaintext.
   - **TLS 1.3:** Verify the AEAD tag first (decrypt-and-verify), which simultaneously confirms integrity and recovers the plaintext.
4. **Decompression (TLS 1.2):** If compression was used, decompress the plaintext.
5. **Fragment reassembly:** Reassemble fragmented records into complete messages for the appropriate sub-protocol handler.
6. **Dispatch:** Deliver the message to the appropriate handler based on ContentType (e.g., Handshake messages go to the Handshake Protocol handler; Application Data records are delivered to the application).

### Supported Content Types

| ContentType Value | Meaning |
|-------------------|---------|
| 20 (0x14) | ChangeCipherSpec (TLS 1.2 and earlier only) |
| 21 (0x15) | Alert |
| 22 (0x16) | Handshake |
| 23 (0x17) | Application Data |
| 24 (0x18) | Heartbeat (optional, defined in RFC 6520) |

---

## 2. The TLS Handshake Protocol

The TLS Handshake Protocol is responsible for **negotiating the parameters of a secure session** between client and server. It performs key exchange, authentication, cryptographic parameter negotiation, and the derivation of all session keys used by the Record Protocol. The handshake can be viewed as a **secure state transition**: both parties move from an "unconnected" state to a "connected" state where all subsequent records are protected.

### Structure of a TLS Handshake Message

Each Handshake message has the following header:

| Field | Size | Description |
|-------|------|-------------|
| Message Type | 1 byte | Identifies the handshake message type |
| Length | 3 bytes | Length of the message body |
| Body | variable | Message-specific content |

### Major Handshake Message Types

| Type | Byte | TLS 1.3 Name | Role |
|------|------|-------------|------|
| ClientHello | 1 | ClientHello | Client initiates; sends supported versions, cipher suites, extensions, random values, and optionally a DH/ECDH public key share |
| ServerHello | 2 | ServerHello | Server responds; selects version, cipher suite, DH/ECDH parameters; sends its random value |
| EncryptedExtensions | 8 | EncryptedExtensions | Server sends non-cryptographic extensions (e.g., SNI echo); encrypted after ServerHello |
| Certificate | 11 | Certificate | Server presents its X.509 certificate chain (and optionally client certificate) |
| CertificateVerify | 15 | CertificateVerify | Entity proves possession of the private key corresponding to the certificate by signing the handshake transcript |
| Finished | 20 | Finished | Sent by both sides after key derivation; contains a MAC over the entire handshake transcript to verify handshake integrity |
| NewSessionTicket | 4 | NewSessionTicket | Server offers a session ticket for resumption (TLS 1.3) |
| KeyUpdate | 24 | KeyUpdate | One party requests an update to the encryption keys without renegotiation |

*(TLS 1.2 additional types: ServerKeyExchange, ServerHelloDone, ClientKeyExchange, CertificateRequest, CertificateStatus, HelloRetryRequest.)*

### High-Level Operations of the Handshake Protocol

#### Phase 1: ClientHello

The client initiates the handshake by sending a **ClientHello** message containing:
- A list of **supported TLS versions** (e.g., TLS 1.2, TLS 1.3).
- A list of **cipher suites** (each cipher suite specifies the key exchange, authentication, bulk encryption, and MAC/AEAD algorithms).
- A list of **supported extensions** (e.g., Server Name Indication (SNI), Supported Groups (elliptic curves for ECDHE), Signature Algorithms, Extended Master Secret, Key Share).
- A **32-byte random value** (`ClientHello.random`) containing a timestamp and cryptographic randomness, used in key derivation and to prevent replay attacks.
- A **Session ID** (for session resumption in TLS 1.2; in TLS 1.3, session resumption uses session tickets).
- In TLS 1.3, the client may also include its **key share** (ephemeral public key) for each supported group, enabling 1-RTT handshakes.

#### Phase 2: ServerHello and Key Exchange

The server responds with a **ServerHello** message:
- Selecting the highest mutually supported **TLS version**.
- Selecting a single **cipher suite** from the client's list.
- Sending its own **32-byte random value** (`ServerHello.random`).
- Optionally indicating a change in session ID for resumption.
- Processing client extension requests and sending corresponding server extensions.

In TLS 1.3, the server may send a **HelloRetryRequest** (a special ServerHello with an empty cipher suite list) to request additional key shares from the client if it does not support any of the groups offered. This is a key feature of the redesigned handshake.

The server then sends:
- **EncryptedExtensions** (TLS 1.3 only): Non-cryptographic extension data. This is the first message encrypted with the negotiated keys.
- **Certificate**: The server's X.509 certificate chain, allowing the client to authenticate the server.
- **CertificateVerify**: A digital signature over the entire handshake transcript using the server's private key, proving the server possesses the private key corresponding to the certificate.
- **Finished**: A MAC-verified checksum of the entire handshake transcript. In TLS 1.3, this is an AES-GCM encrypted message carrying a `verify_data` value derived from the HKDF-based key schedule. The `verify_data` is the final step of the key derivation, and its successful verification confirms that both parties have computed identical keys.

In TLS 1.2, the server additionally sends:
- **ServerKeyExchange** (if the key exchange requires it, e.g., DHE/ECDHE): Contains the server's ephemeral DH/ECDH parameters, signed by the server's certificate private key.
- **ServerHelloDone**: Signals that the server has finished its part of the handshake.

#### Phase 3: Client Key Exchange and Key Derivation

The client sends:
- **Certificate** (optional, for mutual authentication): The client's X.509 certificate chain.
- **CertificateVerify** (if client cert provided): Signature proving possession of the client's private key.
- **ClientKeyExchange**: In TLS 1.2, this carries the client's DH/ECDH public value or RSA-encrypted pre-master secret. In TLS 1.3, the client's key share was already included in the ClientHello, so this message is eliminated.
- **Finished**: The client's MAC/verified checksum of the handshake transcript, sent under the newly derived keys.

#### Phase 4: Key Derivation

The actual cryptographic keys are derived using the **PRF (Pseudo-Random Function)** in TLS 1.2, or the **HKDF (HMAC-based Key Derivation Function)** in TLS 1.3.

**TLS 1.2 key derivation:**
```
pre_master_secret = DH_agreement(client_random, server_random)
master_secret = PRF(pre_master_secret, "master secret", 
                     ClientHello.random + ServerHello.random)
key_block = PRF(master_secret, "key expansion",
                 ServerHello.random + ClientHello.random)
```
The `key_block` is split into client_write_MAC_key, server_write_MAC_key, client_write_key, server_write_key, client_write_IV, and server_write_IV.

**TLS 1.3 key derivation (simplified):**
```
derived = HKDF-Expand-Hash(ZeroHash, "derived", Hash(empty_string), 16)
HSK = HKDF-Extract(Salt, ServerHello.key_exchange)
derived_1 = HKDF-Expand-Hash(HSK, "handshake", Hash(ClientHello.key_exchange), 32)
CKP = HKDF-Expand-Hash(derived_1, "c p hash", Hash(ClientHello), 32)
SCK = HKDF-Expand-Hash(HSK, "s c hash", CKP, 32)
SCT = HKDF-Expand-Hash(SCK, "client applied", Hash(handshake_records), 32)
```
TLS 1.3 introduces separate keys for client and server in each direction, per handshake phase, and derives keys incrementally: the early data key, the handshake key, and the application data key. This is called the **key schedule** and is a significant design improvement.

#### Phase 5: Secure Communication

Once the Finished messages are exchanged and verified, the handshake is complete. The Record Protocol now uses the negotiated encryption and MAC/AEAD algorithms, with the derived keys and IVs, to protect all subsequent **Application Data** records.

### Special Handshake: Session Resumption

TLS supports session resumption to avoid the full handshake overhead for repeat connections:
- **TLS 1.2 Session ID:** The server stores session state indexed by a session ID. On reconnect, the client sends the session ID, and if the server finds a match, the master secret is reused.
- **TLS 1.3 Session Tickets:** The server encrypts the session state into a ticket (using a server-held key). The client sends the ticket in ClientHello, and the server decrypts it to recover the session state. This is preferred as it is scalable and enables load balancing.
- **TLS 1.3 0-RTT:** When resuming, the client can send early data (Application Data) before the handshake completes, at the cost of replays within a small window.

---

## 3. How the Handshake and Record Protocols Relate

The relationship between the Handshake and Record protocols is fundamental to TLS's architecture:

### 3.1 Record Protocol as the Transport for Handshake Messages

**Every Handshake message is encapsulated as a TLS Record.** The ContentType field of the Record header is set to `Handshake` (0x16) for all handshake messages. This means:
- The Record Protocol provides the low-level framing, length encoding, and (after the handshake) confidentiality and integrity guarantees for Handshake messages.
- The Handshake Protocol is **a consumer** of the Record Protocol's services, just like Application Data and Alert protocols.

This layering is what gives TLS its compositional elegance: the Record Protocol is a general-purpose secure transport, and all TLS sub-protocols are implemented as different kinds of records.

### 3.2 The Chicken-and-Egg Problem

A subtle but important design challenge: **the Handshake Protocol messages themselves must be protected**, but the Record Protocol cannot apply encryption until keys are negotiated. TLS resolves this as follows:

- **Before key derivation:** Handshake messages are sent as **unencrypted plaintext records**. However, they are authenticated through the cryptographic binding of the Finished messages (a MAC of the entire handshake transcript). An active attacker who modifies any handshake message will cause the Finished verification to fail, and the connection will be aborted.
- **After key derivation (Finished exchange):** All subsequent records (including any further handshake messages like KeyUpdate) are encrypted by the Record Protocol.

In TLS 1.3, **EncryptedExtensions** is the first message to be encrypted (after ServerHello), because the keys can be derived incrementally as soon as the key exchange material is known. This is a significant improvement over TLS 1.2, where **all** handshake messages (including the server's certificate and CertificateVerify) were sent in plaintext, exposing the server's identity and keying material to passive eavesdroppers.

### 3.3 Timeline of a Typical TLS 1.3 Handshake

```
Client                          Server
  |--- ClientHello ------------->|   (unencrypted record, ContentType=Handshake)
  |<-- ServerHello -------------|   (unencrypted record, ContentType=Handshake)
  |<-- EncryptedExtensions -----|   (first encrypted record!)
  |<-- Certificate -------------|   (encrypted)
  |<-- CertificateVerify -------|   (encrypted)
  |<-- Finished ----------------|   (encrypted)
  |--> ClientFinished --------->|   (encrypted)
  |<-- Application Data --------|   (encrypted application data)
```

In TLS 1.3, because the client may send its key share in the ClientHello, the server can derive keys immediately after ServerHello, enabling EncryptedExtensions to be the first encrypted record.

### 3.4 Alert and ChangeCipherSpec Records

- **Alert records** (ContentType=21) are sent by either party to signal warning or fatal conditions (e.g., handshake failure, bad record MAC). Alerts can be sent at any time, and are sent unencrypted in some cases (to inform the peer of a problem).
- **ChangeCipherSpec** (ContentType=20) is a single-byte message in TLS 1.2 that signals "the next record will be encrypted." In TLS 1.3, this message was removed because encryption transitions are handled transparently by the key schedule.

### 3.5 Summary of the Relationship

| Aspect | Record Protocol | Handshake Protocol |
|--------|----------------|-------------------|
| **Role** | Secure transport (framing + encryption/integrity) | Key negotiation and authentication |
| **Layer position** | Substrate (lower) | Sub-protocol (upper, built on Record) |
| **When active** | Always (from first byte to last) | Only during session setup and updates |
| **What it sends** | Records with ContentType: Handshake, Application Data, Alert, etc. | Handshake messages (ClientHello, ServerHello, Certificate, Finished, etc.) |
| **Independence** | Can operate independently (e.g., with pre-shared keys or PSK-only) | Requires Record Protocol as its transport |

The two protocols are **cooperatively dependent**: the Record Protocol provides the initial unencrypted (but integrity-protected via Finished) transport needed for the Handshake Protocol to run, and the Handshake Protocol configures the Record Protocol with the keys, algorithms, and parameters needed to protect all subsequent communication. Without the Handshake Protocol, the Record Protocol has no keys to use. Without the Record Protocol, the Handshake Protocol has no way to transport its messages.
