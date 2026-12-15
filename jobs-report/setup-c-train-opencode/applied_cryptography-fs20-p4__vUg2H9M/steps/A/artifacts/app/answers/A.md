# Problem 4A — Main Security Goals of the TLS Protocol

## 1. Confidentiality (Privacy)

**Goal:** Ensure that only the intended communicating parties can read the transmitted data. Third-party eavesdroppers — whether passive listeners on the network or intermediate proxies without authorization — gain no meaningful information from the traffic.

**How TLS achieves it:** After the handshake completes, a set of symmetric session keys is established (record-layer encryption keys). All application data is encrypted using a symmetric cipher in an authenticated-encryption mode (e.g., AES-GCM or ChaCha20-Poly1305 in TLS 1.2+). In TLS 1.0/1.1, AES-CBC was used with an HMAC-based MAC (encrypt-then-MAC was later mandated in RFC 7366). Confidentiality guarantees that even an active adversary who can observe all records cannot recover the plaintext without the session keys.

**Scope:** Confidentiality protects both the application data payload and, to a significant extent, metadata about the handshake (though not IP addresses, port numbers, or SNI, which may leak via network-layer observations).

---

## 2. Data Integrity (Message Integrity)

**Goal:** Ensure that data has not been altered, inserted, or deleted in transit by any third party. Any modification of the ciphertext or handshake messages by an active attacker must be detected and cause the connection to be terminated.

**How TLS achieves it:** TLS uses message authentication codes (MACs) in conjunction with encryption. In TLS 1.2, the default construction is HMAC over the encrypted record payload (or the recommended encrypt-then-MAC). In TLS 1.3, all encryption modes are AEAD (Authenticated Encryption with Associated Data) such as AES-GCM or ChaCha20-Poly1305, which provide both confidentiality and integrity in a single primitive. Integrity is ensured at the record layer for all records, including handshake messages, change-spec records, and application data.

**Scope:** Integrity protects every byte that is transmitted: handshake messages (including extensions and certificates), alert messages, and application data.

---

## 3. Authentication

**Goal:** Each party (or at least one party) must be able to cryptographically verify the identity of the other party before trusting the communication channel. This prevents man-in-the-middle (MITM) attacks where an adversary impersonates one or both endpoints.

**How TLS achieves it:**
- **Server authentication (mandatory):** The server presents a X.509 certificate chain during the handshake. The client validates the chain by verifying the certificate signature using a trusted root CA, checking that the certificate has not expired, and confirming that the certificate's subject name matches the server's hostname (via the Common Name or Subject Alternative Name fields). The server proves possession of the private key by signing the handshake transcript (in TLS 1.2) or computing a CertificateVerify message (in TLS 1.3).
- **Client authentication (optional):** The server may request a client certificate. The client authenticates itself by presenting a certificate and proving possession of the corresponding private key via a CertificateVerify message. This is used in mutual TLS (mTLS) environments.

**Scope:** Authentication ensures that the peer is the entity it claims to be, preventing impersonation and MITM attacks.

---

## 4. Replay Protection

**Goal:** Prevent an attacker from capturing valid protocol messages (handshake records or application data) and retransmitting them later to achieve unauthorized effects — such as re-establishing a session, replaying a transaction, or confusing the peer's state machine.

**How TLS achieves it:**
- **Handshake replay protection:** Each handshake message includes a `sequence_number` field. In TLS 1.3, the handshake transcript used to derive keys and to sign/verify is a running hash of all handshake messages in order, so replaying a previous handshake would produce an inconsistent transcript hash and fail verification. TLS 1.3 also mandates that each connection use a new random `ClientHello.random` and `ServerHello.random`, preventing key reuse across connections from the same session ticket or PSK.
- **Application data replay protection:** The record layer maintains a per-key monotonic sequence number. In TLS 1.3, AEAD constructions use this sequence number as a nonce. If a record with a non-monotonically increasing sequence number is received, the record is rejected. In TLS 1.2, the sequence number is fed into the MAC computation (though not into the encryption nonce), allowing the receiver to detect out-of-order or replayed records.

**Scope:** Replay protection ensures freshness of both handshake negotiations and individual application data records.

---

## 5. Perfect Forward Secrecy (PFS)

**Goal:** Ensure that the compromise of long-term server (or client) credentials — such as a private key — in the future does not allow an adversary to decrypt previously recorded encrypted sessions. Past session keys must not be derivable from long-term secrets alone.

**How TLS achieves it:** PFS is achieved when the key exchange used in the handshake is ephemeral. In TLS, this means using ephemeral Diffie-Hellman (DHE, RFC 4279) or elliptic-curve Diffie-Hellman (ECDHE, RFC 8446). Each session generates fresh ephemeral key pairs, and the shared secret is derived from the ephemeral values rather than directly from the server's long-term private key. In TLS 1.3, all key exchange modes (ECDHE and PSK with external key establishment) provide PFS by design.

**Scope:** PFS protects historical traffic. Without PFS, an adversary who records encrypted traffic today could decrypt it years later after obtaining the server's private key (a threat known as "harvest now, decrypt later").

---

## 6. Secure Handshake Negotiation (Protocol Integrity)

**Goal:** Ensure that the parties agree on a mutually supported set of protocol parameters (version, cipher suites, extensions) without the possibility of an active adversary forcing them to downgrade to weaker settings.

**How TLS achieves it:**
- **Downgrade protection:** TLS 1.3 introduces the `supported_versions` extension and includes the negotiated version explicitly in the transcript hash, preventing downgrade attacks (e.g., forcing TLS 1.0 from a TLS 1.3-capable client). In TLS 1.2, the `DowngradeSignal` mechanism (RFC 7507) and the `fallback_SCSV` cipher suite signal (RFC 7507) mitigate version-downgrade attacks.
- **Cryptographic binding of the handshake:** In TLS 1.3, the `Finished` messages are derived from a HMAC of the entire handshake transcript using the handshake traffic key. This binds the entire set of negotiated parameters, certificates, and key-exchange values together cryptographically. Any alteration by an attacker would cause the `Finished` verification to fail. In TLS 1.2, a similar mechanism exists via the master secret derivation, though it is less robust against certain attacks.

**Scope:** This goal ensures that the cryptographic state established during the handshake faithfully reflects what both parties agreed to, preventing manipulation of the parameter negotiation.

---

## Summary Table

| Goal | Protects Against | Mechanism |
|------|-----------------|-----------|
| Confidentiality | Passive eavesdropping | Symmetric encryption of records |
| Integrity | Tampering / corruption | MAC (TLS 1.2) / AEAD (TLS 1.3) |
| Authentication | MITM / impersonation | X.509 certificates + digital signatures |
| Replay protection | Message replay | Monotonic sequence numbers + transcript hash |
| Forward secrecy | Long-term key compromise | Ephemeral key exchange (DHE/ECDHE) |
| Handshake integrity | Downgrade / negotiation attack | Cryptographic binding of transcript |

These six goals together form the comprehensive security foundation of the Transport Layer Security protocol, addressing both the threats identified in its design and those discovered during decades of real-world deployment.
