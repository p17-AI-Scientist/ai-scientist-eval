

# Answer to Question A

The main security goals of the TLS protocol are to establish a secure communication channel over an inherently untrusted network (e.g., the Internet) by guaranteeing the following four cryptographic properties:

1. **Confidentiality**
   - *Claim:* Transmitted application data must remain unreadable to any passive adversary.
   - *Rigorous Reasoning:* Confidentiality is achieved during the TLS handshake through a secure key agreement protocol (e.g., RSA key transport or ephemeral Diffie-Hellman/EC-DHE). This establishes shared symmetric keys known only to the two peers. All subsequent record-layer data is encrypted using a symmetric cipher (e.g., AES-GCM or ChaCha20-Poly1305). Since the adversary lacks the derived session keys, they cannot recover plaintext from ciphertext, thus satisfying confidentiality under standard indistinguishability definitions (IND-CPA/IND-CCA2).

2. **Integrity (Data Authenticity)**
   - *Claim:* An active attacker must not be able to modify, insert, or delete transmitted data without detection.
   - *Rigorous Reasoning:* TLS guarantees integrity by binding a cryptographic checksum to every record. In TLS 1.2, this is achieved via a MAC (e.g., HMAC-SHA256) applied to the plaintext and sequence numbers. In TLS 1.3, integrity is natively provided by AEAD (Authenticated Encryption with Associated Data) schemes, which produce a tag that depends on both the ciphertext and associated data. The receiver verifies the tag before decryption/processing; any alteration to the ciphertext or header will cause verification to fail with overwhelming probability, ensuring unforgeability (EUF-CMA).

3. **Authentication**
   - *Claim:* Peers must cryptographically verify the identity of their communication partner, with server authentication mandatory and client authentication optional.
   - *Rigorous Reasoning:* Authentication relies on a Public Key Infrastructure (PKI) and X.509 certificates. During the handshake, the server proves possession of the private key corresponding to the public key in its certificate by generating a digital signature over all previous handshake messages (via the `CertificateVerify` message) or by successfully decrypting a client-generated premaster secret. This binds the identity to the cryptographic exchange and prevents man-in-the-middle attacks. Optional client authentication follows the same mechanism, ensuring mutual identity verification when required.

4. **Replay Protection**
   - *Claim:* An attacker must not be able to successfully retransmit or delay previously captured valid records.
   - *Rigorous Reasoning:* TLS prevents replays through explicit or implicit 64-bit record sequence numbers. These numbers are monotonically increasing, never reset during a connection, and are cryptographically bound to the protected data (either as part of the AEAD nonce/associated data or as input to the MAC computation). Because the cryptographic verification depends on the exact sequence number, any retransmitted record will carry a duplicate or out-of-order sequence number, causing the integrity check to fail.

**Synthesis:** Together, these goals ensure that TLS provides a secure, authenticated, and tamper-resistant channel. While forward secrecy (via ephemeral key exchange) is a critical design property in modern TLS deployments, it serves to limit the blast radius of long-term key compromise rather than constituting a base protocol goal. The four objectives above remain the foundational security guarantees of the TLS specification (RFC 5246 and RFC 8446).