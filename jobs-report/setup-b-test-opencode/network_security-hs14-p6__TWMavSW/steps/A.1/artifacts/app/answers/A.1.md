# Question A.1 — Perfect Forward Secrecy in TLS

## Principle

Perfect forward secrecy (PFS) guarantees that the compromise of a server's long-term identity key (e.g., an RSA or ECDSA signing certificate) **does not** allow an attacker to decrypt any past or future TLS sessions.

## How PFS is Achieved

### Problem without PFS

In TLS handshake variants that use **static RSA key transport**, the client generates a *pre-master secret*, encrypts it with the server's **long-term public key**, and sends it to the server. Both sides then derive session keys from this pre-master secret. If an attacker later obtains the server's long-term private key, they can decrypt any recorded session's pre-master secret and reconstruct all session keys — breaking confidentiality for all past traffic.

### Solution: Ephemeral Key Exchange

PFS is achieved by using an **ephemeral (short-lived) key exchange** for every TLS session so that the session key material never derives from the server's long-term key. Instead, the long-term key is used **only for authentication** (signing the handshake), not for key transport.

Specifically, PFS is obtained with these TLS key exchange mechanisms:

- **DHE** (Ephemeral Diffie–Hellman, RFC 2818/4279): each side generates a fresh, random ephemeral DH private key and ephemeral public value. The shared secret is $g^{ab} \pmod{p}$, derived from both parties' ephemeral nonces $a$ and $b$. The server signs its ephemeral public value with its long-term private key for authentication.

- **ECDHE** (Ephemeral Elliptic-curve Diffie–Hellman, RFC 4492): the same idea, but using elliptic-curve arithmetic. Each side generates a fresh ephemeral EC key pair; the shared secret is computed from the two ephemeral points. Again, the server signs its ephemeral public value with its long-term key.

### Why This Provides Perfect Forward Secrecy

The security argument rests on the **ephemeral Diffie–Hellman (or ECDH) problem**:

1. The shared session key depends on **both** ephemeral nonces ($a$ from the client, $b$ from the server).
2. Each ephemeral private key is used for **exactly one session** and is then **discarded**.
3. An attacker who later learns the server's long-term private key can verify the handshake signatures (proving authenticity), but cannot compute the shared secret because that requires either $a$ or $b$, neither of which is revealed by the long-term key.
4. Recovering $a$ or $b$ from their public values is computationally infeasible under the hardness assumptions of the discrete logarithm problem (for DHE) or the elliptic-curve discrete logarithm problem (for ECDHE).

Therefore, past session keys remain secure even after the long-term key is compromised — this is the definition of **perfect forward secrecy**.

### Summary Statement

> PFS in TLS is achieved by using **ephemeral Diffie–Hellman (DHE or ECDHE)** key exchange, where each session establishes a fresh shared secret from independently generated temporary keys. The server's long-term key signs these ephemeral values for authentication, but does not participate in deriving the session key. Since ephemeral keys are destroyed after use and cannot be derived from public values or the long-term key, compromising the long-term key reveals no information about past session keys.
