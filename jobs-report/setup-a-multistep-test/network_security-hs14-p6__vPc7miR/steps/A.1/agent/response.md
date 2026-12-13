

Perfect Forward Secrecy (PFS) in TLS is achieved by ensuring that the session encryption keys are derived from temporary, per-session keys rather than from the server’s long-term private key. This is formally realized through **ephemeral Diffie-Hellman key exchange** (DHE or ECDHE).

The principle operates as follows:
1. **Ephemeral Key Generation**: During each TLS handshake, the client and server independently generate unique, short-lived key pairs. These keys exist only for the duration of the session.
2. **Key Agreement via Hard Mathematical Problem**: Both parties exchange their ephemeral public keys and independently compute a shared pre-master secret using the Diffie-Hellman protocol. Mathematically, this relies on the computational infeasibility of the discrete logarithm problem (or elliptic curve discrete logarithm problem, EC-DLP). Given only the public parameters and exchanged public keys, an adversary cannot derive the private exponents needed to compute the shared secret.
3. **Authentication Decoupled from Key Exchange**: The server’s long-term private key is used exclusively to cryptographically sign its ephemeral public key (e.g., in `ECDHE_RSA` or `ECDHE_ECDSA`). This authenticates the handshake without mathematically linking the session key to the long-term key.
4. **Secure Discard of Ephemeral Secrets**: Immediately after deriving the session keys, all ephemeral private keys are permanently deleted from memory.

**Rigorous Security Guarantee**: Because session keys depend solely on transient private exponents that are never transmitted and are irreversibly destroyed, compromising the server’s long-term private key at any later time provides no mathematical pathway to reconstruct past shared secrets. Thus, historical session confidentiality is preserved even under long-term credential compromise, satisfying the definition of perfect forward secrecy.