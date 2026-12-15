# RSA vs. Diffie‑Hellman (DH) Key‑Exchange

**Main difference** – the way the *session secret* is obtained.

- **RSA‑based key exchange** (the classic TLS “RSA” cipher suite) encrypts a freshly generated *pre‑master secret* with the server’s long‑term RSA public key.  The server decrypts it with its private key and both sides derive the master secret from that value.  The secret is **sent** (in encrypted form) and is tied to a *static* key pair.

- **DH‑based key exchange** (DHE/ECDHE) performs a *key‑agreement* protocol: client and server each generate an **ephemeral** DH key pair, exchange the public components, and compute the same shared secret `g^{ab}` (or the elliptic‑curve equivalent) without ever transmitting the secret itself.  The long‑term key is used only for **authentication** (signing the DH parameters).

Consequences:
1. **Forward secrecy** – DH’s use of fresh, per‑connection exponents means past sessions remain secret even if the server’s long‑term private key is later compromised; RSA lacks this property because the same private key can decrypt recorded pre‑master secrets.
2. **Authentication vs. confidentiality** – RSA combines authentication and key transport in one step; DH separates them (authentication by signatures, confidentiality by agreement).

Thus, the essential distinction is that RSA transports an encrypted secret using a static key, whereas DH derives the secret through a collaborative, ephemeral agreement, providing forward secrecy.
