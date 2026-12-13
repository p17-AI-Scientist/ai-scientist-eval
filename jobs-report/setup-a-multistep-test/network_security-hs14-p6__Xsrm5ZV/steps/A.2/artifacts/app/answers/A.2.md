**/app/answers/A.2.md**

```markdown
## RSA vs. Diffie–Hellman (DH) Key Exchange in TLS

| Aspect | RSA Key Exchange | (Ephemeral) Diffie–Hellman Key Exchange |
|--------|------------------|------------------------------------------|
| **Mechanism** | The client generates a *pre‑master secret* (PMS) randomly, encrypts it with the server’s long‑term RSA public key (taken from the server certificate), and sends the ciphertext to the server. The server decrypts with its RSA private key to recover the PMS. | Both client and server generate fresh **ephemeral** DH key pairs (e.g., \( (g^a, a) \) and \( (g^b, b) \)). They exchange the public components \( g^a \) and \( g^b \). Each side computes the shared secret \( K = g^{ab} \) (or \( K = a\cdot(g^b) = b\cdot(g^a) \) on an elliptic curve). |
| **Use of long‑term keys** | The server’s RSA private key is used **directly** to decrypt the PMS, thus it participates in key derivation. | The server’s long‑term key (RSA/ECDSA) is used **only for authentication** (signing the handshake transcript). The DH exchange itself uses *ephemeral* keys that are discarded after the handshake. |
| **Forward Secrecy** | **Absent**: If the server’s RSA private key is later compromised, every past session PMS can be recovered by decrypting the stored ciphertexts, breaking confidentiality of all previous sessions. | **Provided** (when using DHE/ECDHE): Compromise of the long‑term signing key does **not** enable reconstruction of past shared secrets because the ephemeral DH private exponents are never stored and are computationally infeasible to recover from the public DH parameters. |
| **Computational assumptions** | Security relies on the hardness of the RSA problem (integer factorisation). | Security relies on the hardness of the Diffie–Hellman problem in the chosen group (discrete‑log or elliptic‑curve DLP). |
| **Performance considerations** | RSA decryption is relatively expensive for the server, but the client only performs a single RSA encryption operation. | DH requires modular exponentiations (or EC scalar multiplications) on both sides; with modern curves (e.g., X25519) the cost is comparable or lower than RSA decryption, and the operations are symmetric. |
| **Typical TLS cipher suites** | `TLS_RSA_WITH_...` (static RSA‑based key exchange). | `TLS_DHE_RSA_WITH_...` or `TLS_ECDHE_RSA_WITH_...` (ephemeral DH‑based key exchange). |

### Core Difference

The **core difference** is that **RSA key exchange encrypts a randomly generated secret with a long‑term public key**, making the long‑term private key a critical component of confidentiality, whereas **DH key exchange derives a shared secret from two *ephemeral* key pairs via a Diffie–Hellman computation**, and the long‑term key is used only for authentication. Consequently, DH‑based exchanges can achieve perfect forward secrecy, while RSA‑based exchanges cannot.
