# Problem 4A — Security Goals of the TLS Protocol

The Transport Layer Security (TLS) protocol, defined primarily in [RFC 8446](https://datatracker.ietf.org/doc/html/rfc8446) (TLS 1.3) and its predecessors, was designed to provide a set of cryptographic security services over a network. Its **main security goals** are:

---

## 1. Confidentiality

**Goal:** Ensure that only the intended communicating parties can read the transmitted data; third parties (eavesdroppers) must not be able to learn the content of the communication.

**How TLS achieves it:**
- All application data exchanged after the handshake is encrypted using symmetric ciphers (e.g., AES-GCM, ChaCha20-Poly1305).
- The symmetric session keys are derived from a shared secret established via an authenticated key-exchange mechanism (ECDHE, DHE, RSA key transport).
- TLS explicitly provides *forward secrecy* (perfect forward secrecy, PFS) when ephemeral key exchange (ECDHE/DHE) is used: compromising a server's long-term private key does not allow decryption of past sessions.

---

## 2. Integrity (Data Integrity)

**Goal:** Ensure that data has not been altered in transit by any third party. Any modification to the plaintext or ciphertext must be detectable by the receiver.

**How TLS achieves it:**
- Every record sent over TLS includes an Integrity Check Value (ICV) via a Message Authentication Code (MAC).
- In TLS 1.2, the Encrypt-then-MAC construction was standardized to prevent padding oracle attacks.
- In TLS 1.3, all records use authenticated encryption (AEAD) ciphers such as AES-GCM or ChaCha20-Poly1305, which natively provide confidentiality and integrity in a single operation.

---

## 3. Authentication

**Goal:** Verify the identities of the communicating parties before any application data is exchanged.

**How TLS achieves it:**
- **Server authentication** is mandatory: the server proves its identity by presenting a certificate issued by a trusted Certification Authority (CA), and signs the key-exchange parameters to prove possession of the corresponding private key.
- **Client authentication** is optional but supported: the client may present a certificate and sign verification data (the `CertificateVerify` message).
- Authentication is binding to the key-exchange parameters through the handshake transcript hash (Finished message), preventing downgrade and man-in-the-middle attacks.

---

## 4. Replay Protection

**Goal:** Ensure that an attacker cannot inject previously seen (replayed) messages into a session, thereby preventing actions such as duplicating a payment request or re-authenticating with stale credentials.

**How TLS achieves it:**
- Each TLS record carries a monotonically increasing sequence number, which is incorporated into the AEAD cipher's nonce.
- An attacker cannot successfully replay a record with an old sequence number because the receiver will detect the nonce reuse or reject out-of-order records.
- The handshake transcript hash binds all handshake messages together, so a replayed handshake will not match the current session context.

---

## 5. Secrecy of Connection Metadata (Partial)

**Goal:** Minimize the amount of information exposed to passive observers, including the ability to determine which parties are communicating and what protocols are in use.

**How TLS achieves it:**
- The application layer data (the record payload) is encrypted, so eavesdroppers cannot see the actual content.
- TLS 1.3 reduced the number of plaintext-carrying messages in the handshake (e.g., the server certificate is now encrypted in the `EncryptedExtensions` phase), reducing the information leaked to passive observers during the handshake.

---

## 6. Secure Downgrade Protection

**Goal:** Prevent an active adversary from forcing the protocol participants to agree on a weaker version of TLS or on weaker cryptographic algorithms (e.g., forcing TLS 1.0 or a null cipher).

**How TLS achieves it:**
- TLS 1.3 introduced a Version Implementation Hack in the `Supported Versions` extension to avoid the "3-byte version" downgrade attacks that plagued TLS 1.2 and earlier.
- Both the ClientHello and ServerHello carry a `SupportedVersions` extension, and the chosen version is implicitly bound into the key derivation.

---

## Summary Table

| Security Goal | Mechanism |
|---|---|
| Confidentiality | Symmetric encryption of records (AES-GCM, ChaCha20-Poly1305) |
| Integrity | AEAD authentication tags / Encrypt-then-MAC |
| Authentication | X.509 certificates + digital signatures (ECDSA, RSA, EdDSA) |
| Replay Protection | Monotonically increasing sequence numbers per connection |
| Forward Secrecy | Ephemeral key exchange (ECDHE/DHE) |
| Downgrade Protection | `SupportedVersions` extension + transcript binding |

---

These goals correspond directly to the CIA triad (Confidentiality, Integrity, Authentication) augmented by replay protection and downgrade protection, which are critical for protocol-level security in a multi-version deployment environment.
