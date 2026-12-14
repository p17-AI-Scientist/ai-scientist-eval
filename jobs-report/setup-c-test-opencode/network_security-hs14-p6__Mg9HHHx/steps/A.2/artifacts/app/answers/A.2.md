# RSA vs. Diffie‑Hellman (DH) Key Exchange in TLS

**Main difference** – **How the session key is derived**:

| Aspect | RSA key‑exchange (TLS RSA) | Diffie‑Hellman (DH/ECDH) |
|--------|---------------------------|---------------------------|
| **Mechanism** | The client generates a *pre‑master secret* (random value) and encrypts it with the server’s **static RSA public key** that is contained in the server certificate. The server decrypts it with its **private RSA key**. | Both client and server generate **ephemeral** DH/ECDH key pairs. They exchange the public components and each computes the shared secret `Z = g^{ab}` (or `Z = a·B` on an elliptic curve). The shared secret is then turned into the pre‑master secret.
| **Key material** | Relies on **long‑term** asymmetric key pair (RSA) stored on the server. The secret never changes across hand‑shakes. | Relies on **fresh, per‑handshake** (ephemeral) DH/ECDH key pairs. The long‑term RSA/ECDSA key is only used to **sign** the DH parameters, not to encrypt the secret.
| **Forward secrecy** | Not provided: if the server’s private RSA key is later compromised, all past sessions whose pre‑master secrets were encrypted with that key can be decrypted. | Provides **perfect forward secrecy** (when DHE/ECDHE is used) because the session secret depends on the ephemeral private exponent, which is discarded after the handshake.
| **Computational profile** | RSA decryption is relatively expensive for the server; the client performs only RSA encryption (fast). | DH/ECDH requires exponentiation on both sides; with elliptic curves it is cheaper than classic DH and comparable to RSA.

**In summary**, RSA key exchange encrypts a randomly generated secret with a *static* public key, while DH‑based exchange derives the secret from a *joint* computation of two freshly generated key pairs. This fundamental difference leads to the presence (DH/ECDHE) or absence (RSA) of perfect forward secrecy in TLS sessions.
