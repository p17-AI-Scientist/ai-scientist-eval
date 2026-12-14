# TLS – RSA vs. Diffie‑Hellman (DH) Key Exchange

**Main difference**

| Aspect | RSA key‑exchange (static) | DH (or ECDH) key‑exchange (ephemeral) |
|--------|---------------------------|---------------------------------------|
| **How the premaster secret is obtained** | The client generates a random premaster secret \(P\) and encrypts it with the server’s **long‑term RSA public key** \(K_{pub}\). The ciphertext \(E_{K_{pub}}(P)\) is sent in the `ClientKeyExchange`. The server decrypts it with its **private RSA key** \(K_{priv}\). | Both parties generate **temporary private exponents** (or scalars) – e.g., \(a\) for the client and \(b\) for the server – and exchange the corresponding public DH values \(g^{a}\) and \(g^{b}\). Each side computes the shared secret \(g^{ab}\) (or \(k_{AB}=k_A k_B\) for EC). The shared secret becomes the premaster secret.
| **Role of the long‑term key** | Used **directly** to encrypt/decrypt the premaster secret. The same RSA key can be reused for many connections. | Used **only for authentication**: the DH public values are signed with the server’s long‑term signing key (RSA/ECDSA) so the peer can verify the party’s identity. The actual secret is derived from **ephemeral** DH parameters that are discarded after the handshake.
| **Forward secrecy** | **Absent** – if the server’s RSA private key is later compromised, an attacker can decrypt any previously recorded `ClientKeyExchange` messages and recover the past premaster secrets, thus breaking confidentiality of past sessions. | **Present** (when using DHE/ECDHE) – because the DH private exponents are **ephemeral** and not stored, knowledge of the long‑term signing key does not allow reconstruction of the shared secret. Past sessions remain confidential even after key compromise.
| **Computational properties** | RSA encryption/decryption is a single modular exponentiation with the public or private exponent. | DH requires two exponentiations (one for each side) and a modular (or elliptic‑curve) multiplication to obtain the shared secret; the operations are symmetric and provide key‑agreement without transmitting secret material.

### Summary statement
The essential distinction is that **RSA key exchange encrypts a freshly generated secret with a static long‑term key**, whereas **Diffie‑Hellman key exchange derives the secret collaboratively from temporary, freshly generated DH parameters** that are signed (not encrypted) with the long‑term key. Consequently, DH (in its ephemeral form) offers perfect forward secrecy, while RSA key exchange does not.
