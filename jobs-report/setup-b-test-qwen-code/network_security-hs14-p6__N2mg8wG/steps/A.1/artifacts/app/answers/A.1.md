# TLS – Perfect Forward Secrecy (PFS)

**Principle**

Perfect forward secrecy means that compromise of a long‑term private key (for example, the server’s RSA/ECDSA signing key) **must not** enable an adversary to recover the session keys of previously established TLS connections.  In TLS this property is achieved by using an *ephemeral* key‑exchange algorithm, typically **Diffie‑Hellman (DHE)** or **Elliptic‑Curve Diffie‑Hellman (ECDHE)**, whose private component is generated *fresh for each session* and discarded after the handshake.

**How it works in the TLS handshake**

1. **Negotiation of a PFS‑capable cipher suite** – The client advertises, and the server selects, a suite that contains `DHE` or `ECDHE`.  Cipher suites that use static RSA key exchange do **not** provide PFS.
2. **Generation of ephemeral DH parameters** –
   - The server (and, for authenticated DH, also the client) generates a fresh private exponent \(x\) and computes the corresponding public value \(g^x\) (or \(Q = x\,P\) on an elliptic curve).
   - The public value is sent to the peer inside a `ServerKeyExchange` (and `ClientKeyExchange` for DHE) message, signed with the server’s long‑term signing key to provide authentication.
3. **Derivation of the shared secret** – Both parties compute the Diffie‑Hellman shared secret \(g^{xy}\) (or \(xy\,P\) on the curve) using their own private exponent and the peer’s public value.  This value is *random* and **independent** of any long‑term private key.
4. **Key‑material generation** – The shared secret is mixed with the client and server random nonces in the TLS PRF to produce the *premaster secret*, which is then used to derive the master secret and the symmetric traffic keys.
5. **Ephemeral key disposal** – After the handshake, the ephemeral exponents \(x\) and \(y\) are erased from memory.  Only the derived traffic keys remain.

**Why this gives forward secrecy**

- An attacker who later obtains the server’s long‑term private signing key can verify the signatures in the handshake, but **cannot** reconstruct the Diffie‑Hellman private exponents because they are not stored anywhere.
- Without \(x\) or \(y\), the attacker cannot compute \(g^{xy}\) and therefore cannot recover the premaster secret, nor any of the subsequently derived traffic keys.
- Consequently, any recorded TLS sessions remain confidential even after long‑term key compromise.

**Contrast with non‑PFS key exchange**

When RSA key exchange is used, the client encrypts a randomly generated premaster secret with the server’s RSA public key.  If the server’s RSA private key is later compromised, the attacker can directly decrypt the captured premaster secret and reconstruct all session keys – *no forward secrecy*.

**Summary**

Perfect forward secrecy in TLS is achieved by:
- Selecting an *ephemeral* Diffie‑Hellman‑based key exchange (DHE/ECDHE).
- Generating fresh DH private values per session and discarding them after the handshake.
- Deriving traffic keys from the DH shared secret together with nonces, such that knowledge of the server’s long‑term signing key does not enable recovery of past session keys.

This mechanism guarantees that the confidentiality of past TLS connections is preserved even if the server’s long‑term private key is later exposed.
