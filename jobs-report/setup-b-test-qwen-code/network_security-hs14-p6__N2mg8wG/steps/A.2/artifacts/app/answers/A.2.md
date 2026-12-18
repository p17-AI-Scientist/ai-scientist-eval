# TLS – RSA vs. Diffie‑Hellman Key Exchange

**RSA key exchange** (the traditional *static RSA* used in early TLS versions) and **Diffie‑Hellman (DH) key exchange** (including its elliptic‑curve variant ECDH) are two fundamentally different ways of establishing a shared secret between client and server.

---
## 1. Origin of the shared secret
- **RSA**: The client generates a *random* premaster secret, encrypts it with the server’s *long‑term* RSA public key, and sends the ciphertext to the server.  The server decrypts it with its RSA private key.  The shared secret is therefore **transported** encrypted under a static public key.
- **DH**: Both parties generate fresh *ephemeral* private values (exponents \(x\) and \(y\)).  They exchange the corresponding public values (\(g^x\) and \(g^y\)) and each computes the shared secret \(g^{xy}\) locally.  No secret is ever transmitted; it is *derived* from the exchanged public values.

---
## 2. Authentication method
- **RSA**: Authentication relies on the server’s static RSA certificate.  The server proves possession of the private key by decrypting the premaster secret; the client verifies the certificate chain.
- **DH**: Because DH by itself provides no authentication, TLS combines DH with a *signature* (or a pre‑shared key) using the server’s long‑term signing key.  The `ServerKeyExchange` message contains the DH parameters signed with the server’s RSA/ECDSA signing key, ensuring the DH values are authentic.

---
## 3. Forward secrecy
- **RSA**: Lacks forward secrecy.  If an adversary later compromises the server’s RSA private key, it can decrypt all previously recorded RSA‑encrypted premaster secrets and thus recover the corresponding session keys.
- **DH (DHE/ECDHE)**: Provides *perfect forward secrecy* because the DH private exponents are generated anew for each session and discarded after the handshake.  Even if the server’s long‑term signing key is compromised, the attacker cannot reconstruct the DH shared secret without the erased private exponents.

---
## 4. Computational and size characteristics
- **RSA**: Requires modular exponentiation with a large modulus (e.g., 2048 bits).  The ciphertext size equals the modulus size, leading to relatively large messages.
- **DH/ECDH**: Uses exponentiation in a finite field (classical DH) or point multiplication on an elliptic curve (ECDH).  ECDH offers comparable security with much smaller keys (e.g., 256‑bit curve), resulting in lower bandwidth and faster computation.

---
## 5. Typical usage in TLS
- **RSA key exchange** appears in cipher suites named `TLS_RSA_*`.  These suites are deprecated in modern TLS versions because they do not provide forward secrecy.
- **DH‑based exchange** appears in suites `TLS_DHE_*` (finite‑field DH) and `TLS_ECDHE_*` (elliptic‑curve DH).  These are the recommended suites for contemporary TLS deployments.

---
## 6. Summary of the main difference
The **core distinction** is that **RSA transports a randomly generated secret encrypted under a static public key**, whereas **DH derives the secret from a pair of freshly generated, mutually exchanged public values without transmitting the secret itself**.  Consequently, RSA key exchange does not provide forward secrecy, while DH (when used ephemerally) does, making DH the preferred mechanism for secure modern TLS connections.
