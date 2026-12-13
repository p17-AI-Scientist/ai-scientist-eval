# RSA vs. Diffie‑Hellman (DH) Key‑Exchange in TLS

**Main difference – how the premaster secret is obtained**

| Aspect | RSA key‑exchange | DH (including DHE/ECDHE) key‑exchange |
|--------|------------------|---------------------------------------|
| **Mechanism** | The client generates a random *premaster secret* and **encrypts it with the server’s long‑term RSA public key**. The ciphertext is sent to the server, which decrypts it with its private RSA key. | Both parties generate *ephemeral* private values ( \(a\) for the client, \(b\) for the server) and exchange the corresponding public values \(g^{a}\) and \(g^{b}\). Each side computes the shared secret \(K = g^{ab}\) locally; no secret is ever transmitted.
| **Use of long‑term keys** | The server’s RSA private key is directly involved in *decrypting* the premaster secret. If that key is later compromised, all past sessions can be decrypted. | The server’s long‑term key is used only to **sign** the DH parameters so the peer can verify authenticity. The actual key‑agreement uses *ephemeral* DH values that are discarded after the handshake. Compromise of the long‑term signing key does **not** reveal past shared secrets.
| **Forward secrecy** | Not provided (unless RSA is used in an RSA‑PSS‑based hybrid, but classic RSA key‑exchange lacks PFS). | Provides **perfect forward secrecy** because each session uses fresh DH private exponents that are not stored.
| **Computational profile** | RSA encryption/decryption involves exponentiation with a large public exponent (often 65537) and a private exponent; typically faster for the client (encryption) but slower for the server (decryption). | DH/ECDH involves a single exponentiation on each side; with elliptic curves (ECDHE) the cost is lower and both sides perform comparable work.

**Summary** – RSA key‑exchange delivers the premaster secret by encrypting it with a static RSA public key, making the secret dependent on the server’s long‑term private key.  DH‑based exchange creates a shared secret from *ephemeral* contributions of both peers, so the secret never traverses the network and is independent of the long‑term key, yielding forward secrecy.
