# RSA vs. Diffie–Hellman Key Exchange in TLS

## 1. Underlying Cryptographic Assumptions
- **RSA** relies on the hardness of the *integer factorisation* problem.  The server possesses a long‑term RSA private key `d` (the modular inverse of the public exponent `e` modulo φ(N)).
- **Diffie–Hellman (DH / ECDH)** relies on the hardness of the *discrete‑logarithm* problem in a finite field (or on an elliptic curve).  Both parties generate **ephemeral** private exponents `a` and `b` for each handshake.

## 2. How the Session Key Is Obtained
| Mechanism | Server’s long‑term key | Client contribution | Session key derivation |
|-----------|-----------------------|---------------------|------------------------|
| **RSA key exchange** (TLS ≤1.2) | Server’s RSA private key `d` is used to *decrypt* the premaster secret sent by the client (encrypted with the server’s RSA public key `e`). The premaster secret is chosen randomly by the client. | Client generates a random premaster secret, encrypts it with `e` and sends it. | Both sides apply the TLS PRF to the premaster secret (and the handshake transcript) to obtain the master secret and traffic keys. |
| **DH‑based exchange** (DHE/ECDHE) | Server signs the DH parameters with its long‑term signing key (RSA/ECDSA) to authenticate the exchange, but the **key‑exchange secret itself is not derived from the long‑term key**. | Both client and server generate fresh DH/ECDH key pairs (`g^a` and `g^b` or `a·G` and `b·G`). The shared secret `K = (g^a)^b = (g^b)^a` (or `K = a·Q_S = b·Q_C`) is computed from the exchanged public components. | `K` is fed into the TLS PRF together with the transcript, producing the master secret and traffic keys. |

## 3. Main Difference
The **fundamental distinction** is that **RSA key exchange directly uses the server’s long‑term private key to decrypt a secret that the client sent**, making the session key fundamentally tied to that long‑term key.  In contrast, **DH‑based exchanges generate a *fresh* shared secret from *ephemeral* key material; the long‑term key only authenticates the exchange** (via a signature).  Consequently, DH enables Perfect Forward Secrecy, whereas classic RSA key exchange does not (unless augmented with additional mechanisms). 

---

### Formal statement
> In RSA‑based TLS the session key = `PRF( Dec_{sk_S}(Enc_{pk_S}(R)))`, i.e. the premaster secret `R` is encrypted with the server’s public key and decrypted with the server’s private key.  In DH‑based TLS the session key = `PRF( DHSecret(a,b) )`, where `DHSecret` is computed from freshly generated exponents `a,b`; the long‑term key only signs the DH parameters.

---

*References*: RFC 5246 §7.4.3 (RSA), §7.4.2 (DHE), RFC 8446 §2.1 (ECDHE).