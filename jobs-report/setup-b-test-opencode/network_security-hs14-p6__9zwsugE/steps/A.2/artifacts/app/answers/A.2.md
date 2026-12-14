# Question A.2 — RSA vs. DH-based Key Exchange in TLS

## Core Difference

The fundamental difference between **RSA key exchange** and **Diffie–Hellman (DH) key exchange** in TLS lies in **how the shared secret (pre-master secret) is established** between client and server, which in turn determines whether the protocol provides **perfect forward secrecy (PFS)**.

## RSA Key Exchange

In RSA key exchange (used in TLS 1.2 and earlier, removed in TLS 1.3):

1. The server's long-term **static RSA private key** $d$ and public key $(e, n)$ are part of its certificate.
2. The **client** generates the pre-master secret $S$ (a 48-byte random value), encrypts it with the server's RSA public key, and sends $C = S^e \bmod n$.
3. The **server** decrypts $C$ using its private key to recover $S = C^d \bmod n$.
4. Both sides derive the symmetric session keys from $S$ (along with the client and server random values from the handshake).

**Key characteristics:**
- The client **actively generates** the shared secret $S$ and encrypts it for the server.
- The server **passively recovers** $S$ using its long-term private key $d$.
- No computational Diffie–Hellman problem is involved.
- **No PFS**: if the server's static RSA private key is compromised, an adversary who has recorded the handshake ciphertexts can retroactively decrypt all pre-master secrets and recompute all session keys for every recorded session.

## DH-based Key Exchange (DHE / ECDHE)

In DH-based key exchange:

1. Both client and server **independently generate ephemeral key pairs** for each session:
   - The server chooses a random ephemeral private exponent $b$ and computes $B = g^b \bmod p$ (DHE) or $B = b \cdot G$ (ECDHE), and sends $B$ to the client.
   - The client chooses a random ephemeral private exponent $a$ and computes $A = g^a \bmod p$ (DHE) or $A = a \cdot G$ (ECDHE), and sends $A$ to the server.
2. Both parties compute the **same shared secret** $K = g^{ab} \bmod p$ (DHE) or $K = ab \cdot G$ (ECDHE) via the Diffie–Hellman operation — each side raises the other's public value to its own private exponent.
3. The shared secret $K$ is fed into the TLS key-derivation function to produce the session keys.
4. The server's **long-term signature key** signs the ephemeral DH parameters to authenticate itself and prevent MITM attacks, but it is **not used in computing the shared secret**.

**Key characteristics:**
- The shared secret is **jointly derived** from both parties' ephemeral contributions; neither party chooses it unilaterally.
- Security rests on the **computational Diffie–Hellman (CDH) assumption**: given $(g, g^a \bmod p, g^b \bmod p)$, computing $g^{ab} \bmod p$ is infeasible.
- **PFS is provided**: the ephemeral private exponents $a$ and $b$ are discarded after the session. Even if the server's long-term signing key is later compromised, it reveals nothing about $a$ or $b$, so the shared secret cannot be reconstructed and recorded sessions remain confidential.

## Summary Comparison

| Property | RSA Key Exchange | DH Key Exchange (DHE/ECDHE) |
|---|---|---|
| Who generates the shared secret? | Client only | Both parties jointly (key agreement) |
| What is exchanged? | One-way: encrypted pre-master secret | Two-way: ephemeral public values |
| Long-term key used for? | Encrypting/decrypting the shared secret | Signing the ephemeral parameters only |
| Underlying hardness assumption | RSA problem (factoring) | Computational Diffie–Hellman problem |
| Perfect forward secrecy? | **No** | **Yes** |
| Status in TLS 1.3 | Removed | Mandatory (ECDHE only) |

The essential distinction is thus: RSA key exchange relies on the **asymmetric encryption of a client-chosen secret** using the server's long-term key, while DH key exchange is a **true key agreement** protocol where both parties contribute to the shared secret via a one-way function, and the long-term key is used solely for authentication, not for protecting the key material itself.
