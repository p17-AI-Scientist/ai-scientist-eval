# Problem 4 – Question A

**What are the main security goals of the TLS Protocol?**

TLS (Transport Layer Security) is designed to provide a set of core security properties for communication over an insecure network.  The primary goals are:

1. **Confidentiality**
   - *Goal*: Ensure that the data exchanged between the client and server cannot be read by any passive eavesdropper.
   - *Mechanism*: TLS establishes a shared secret (the *master secret*) after a key‑exchange (e.g., Diffie–Hellman, RSA) and derives symmetric encryption keys.  All application data are encrypted with an authenticated encryption algorithm (e.g., AES‑GCM, ChaCha20‑Poly1305).  The confidentiality guarantee holds as long as the key‑exchange algorithm is hard to invert and the symmetric cipher remains IND‑CPA (and, with AEAD, IND‑CCA) secure.

2. **Integrity (and Authentication of Data)**
   - *Goal*: Detect any modification of transmitted messages by an active attacker.
   - *Mechanism*: Each TLS record includes a Message Authentication Code (MAC) or, in modern AEAD ciphers, an authentication tag.  The receiver verifies this tag before processing the payload, providing strong integrity and authenticity of the data.

3. **Endpoint Authentication**
   - *Goal*: Allow the client (and optionally the server) to verify the identity of the peer they are communicating with, preventing **Man‑in‑the‑Middle (MitM)** attacks.
   - *Mechanism*: The server presents an X.509 certificate signed by a trusted Certificate Authority (CA).  The client validates the certificate chain, checks revocation status, and verifies that the hostname matches the certificate’s Subject Alternative Name.  Optional client authentication (mutual TLS) uses a client certificate for the same purpose.

4. **Forward Secrecy (Perfect Forward Secrecy, PFS)**
   - *Goal*: Ensure that compromise of long‑term private keys does **not** compromise past session keys.
   - *Mechanism*: Ephemeral key‑exchange methods (e.g., DHE, ECDHE) generate fresh DH parameters for each handshake.  The resulting session keys are derived from the ephemeral DH secret, which is discarded after the handshake; thus, past traffic remains protected even if the server’s RSA/ECDSA private key is later exposed.

5. **Replay Resistance**
   - *Goal*: Prevent an attacker from retransmitting previously captured messages to achieve a malicious effect.
   - *Mechanism*: TLS incorporates explicit nonces (sequence numbers) and implicit nonces (initialization vectors derived from the handshake secret) into the MAC/tag computation.  Because each record is uniquely bound to its position in the stream, a replayed record will fail the authentication tag verification.

6. **Negotiable Security Parameters (Algorithm Agility)**
   - *Goal*: Allow the parties to select cryptographic algorithms that meet current security standards while providing a path to deprecate weak primitives.
   - *Mechanism*: The TLS handshake includes a *CipherSuite* negotiation where each side advertises supported algorithms for key‑exchange, authentication, encryption, and MAC/tag.  This flexibility helps maintain the overall security goal as cryptanalysis advances.

### Summary
The main security goals of TLS are **confidentiality, integrity (authenticated encryption), endpoint authentication, forward secrecy, replay resistance, and algorithm agility**.  Together, they protect the communication channel from passive eavesdropping, active tampering, identity spoofing, and future key compromise, while enabling the protocol to evolve securely over time.
