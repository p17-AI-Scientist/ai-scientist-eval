# Problem 4 – Question A

**What are the main security goals of the TLS Protocol?**

TLS (Transport Layer Security) is designed to provide a set of *baseline* security guarantees for communication over an insecure network.  The protocol can be viewed as a composition of several sub‑protocols (handshake, record layer, alert protocol, etc.), each contributing to the overall goals.  The principal goals are:

1. **Confidentiality**
   - *Goal*: Prevent a passive eavesdropper from learning the plaintext of the application data exchanged after the handshake.
   - *Mechanism*: After the handshake a symmetric session key is derived (via the TLS key‑exchange).  All application data is encrypted with an AEAD cipher (e.g., AES‑GCM, ChaCha20‑Poly1305) which provides both encryption and integrity.
   - *Reasoning*: Without confidentiality the TLS tunnel would be no better than a plain TCP connection, defeating the purpose of the protocol.

2. **Integrity (Data Origin Authentication & Message Authentication)**
   - *Goal*: Ensure that any data received by a peer is exactly the data that the sender transmitted, and that it has not been altered, deleted, or injected by a man‑in‑the‑middle (MiTM).
   - *Mechanism*: AEAD ciphers incorporate a MAC (or MAC‑like tag) that is authenticated together with the ciphertext.  For legacy cipher suites the MAC is computed separately (e.g., HMAC‑SHA256) and concatenated with the encrypted payload.
   - *Reasoning*: Integrity protects against tampering attacks such as packet injection, reordering, or modification, which could otherwise compromise higher‑level protocols.

3. **Authentication of the Parties**
   - *Goal*: Provide assurance of the identity of at least the server (and optionally the client) to the peer.
   - *Mechanism*: The server presents an X.509 public‑key certificate signed by a trusted Certificate Authority (CA).  The client validates the certificate chain, verifies the server’s signature on the handshake, and optionally verifies a client certificate.
   - *Reasoning*: Authentication prevents impersonation attacks; a client can be confident it is talking to the intended server, and a server can optionally verify the client’s identity.

4. **Forward Secrecy (Perfect Forward Secrecy – PFS)**
   - *Goal*: Ensure that compromise of long‑term private keys (e.g., the server’s RSA/ECDSA key) does **not** enable an adversary to decrypt past recorded TLS sessions.
   - *Mechanism*: Ephemeral Diffie–Hellman (DHE) or Elliptic‑Curve Diffie–Hellman (ECDHE) key‑exchange generates a fresh session key for each handshake, signed with the long‑term key.
   - *Reasoning*: Without PFS, a later theft of a private key would allow decryption of all previously captured traffic, breaking confidentiality retroactively.

5. **Replay and Ordering Protection**
   - *Goal*: Detect and reject replayed or out‑of‑order records that could be used to subvert the protocol state.
   - *Mechanism*: Each TLS record includes a monotonically increasing sequence number (implicit in the MAC/AEAD).  The receiver keeps track of the highest sequence number seen and rejects records with duplicate or unexpectedly low numbers.
   - *Reasoning*: Replay attacks could otherwise be used to force a party to repeat a previously signed handshake message, leading to denial‑of‑service or other subtle attacks.

6. **Resistance to Downgrade (Version and Cipher‑Suite Negotiation Security)**
   - *Goal*: Prevent an active attacker from forcing the parties to fall back to an older protocol version or weaker cipher suite that is known to be vulnerable.
   - *Mechanism*: The *Supported Versions* extension (TLS 1.3) and the *Cipher Suite* negotiation are cryptographically bound to the handshake transcript via the Finished messages.  In TLS 1.2, the *Renegotiation* and *Secure Renegotiation* extensions mitigate certain downgrade attempts.
   - *Reasoning*: Downgrade attacks (e.g., POODLE, FREAK) compromise the other goals by re‑introducing known weaknesses.

7. **Privacy of Handshake Metadata (Optional)**
   - *Goal*: Hide sensitive information that appears during the handshake (e.g., SNI, client certificate identity) from passive observers.
   - *Mechanism*: TLS 1.3 encrypts most of the handshake after the initial ServerHello, and the Encrypted ClientHello (ECH) extension can protect the SNI.
   - *Reasoning*: Although not a core goal of the original TLS, modern deployments treat metadata leakage as a privacy risk; mitigating it preserves overall confidentiality.

---

### Summary
The TLS protocol is constructed to achieve **confidentiality**, **integrity**, and **authentication**, while also providing **forward secrecy**, **replay protection**, **downgrade resistance**, and (in newer versions) **handshake‑metadata privacy**.  Together these goals establish a secure channel that can be safely used by higher‑level application protocols (HTTP, IMAP, etc.) over an untrusted network.
