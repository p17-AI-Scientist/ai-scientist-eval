# Question A.2 — RSA vs. DH-Based Key Exchange in TLS

## Main Difference

The fundamental difference lies in **how the shared secret is established** and **what role the long-term key plays**:

### RSA Key Transport (e.g., `TLS_RSA_WITH_AES_128_GCM_SHA256`)

- The **client** generates the entire premaster secret (a random value of 48 bytes).
- The client **encrypts** this secret with the server's long-term **RSA public key** and sends it to the server.
- The server **decrypts** it using its long-term **RSA private key**.
- The shared secret is thus *transported* from the client to the server.

The long-term private key is **directly involved in key derivation**: if it is ever compromised, an adversary who recorded the handshake can decrypt all past sessions. **No perfect forward secrecy.**

### Ephemeral Diffie–Hellman (e.g., `TLS_ECDHE_RSA_WITH_AES_128_GCM_SHA256`)

- Both the **client and the server** generate fresh, independent ephemeral key pairs for every session.
- Each side sends its ephemeral public key to the other party.
- Both sides independently **compute** the shared premaster secret from their own ephemeral private key and the peer's ephemeral public key:

  $$S = Y_c^{d_s} = Y_s^{d_c} = g^{d_s d_c} \pmod{p}$$

- The shared secret is thus *derived* — neither party ever transmits it.

The long-term key is used **only for authentication** (signing the ephemeral public values), not for deriving the session key. Even if the long-term private key is later compromised, past session secrets cannot be recovered because that would require solving the Diffie–Hellman problem for each session. **Provides perfect forward secrecy.**

### Summary Comparison

| Property | RSA Key Transport | Ephemeral DH (DHE/ECDHE) |
|---|---|---|
| Who generates the secret? | Client only | Both parties (joint derivation) |
| How is the secret handled? | Encrypted transport | Independent computation |
| Role of long-term key | Decrypts the secret | Signs ephemeral parameters (authentication only) |
| Perfect Forward Secrecy? | No | Yes |
| Computational cost | Server-heavy (one decryption per session) | Both parties (key pair generation + exponentiation per session) |
