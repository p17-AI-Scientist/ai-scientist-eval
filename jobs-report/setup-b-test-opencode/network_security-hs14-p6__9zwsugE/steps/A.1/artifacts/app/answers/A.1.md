# Question A.1 — Perfect Forward Secrecy in TLS

## Principle

**Perfect forward secrecy (PFS)** is a property of a key-exchange protocol whereby the compromise of long-term keys (e.g., a server's static RSA private key or a static Diffie–Hellman parameter set) does **not** enable an adversary to decrypt any past or future TLS sessions established with those keys.

## How PFS is achieved

PFS is achieved by ensuring that the **ephemeral session key** used to encrypt a TLS record is derived from a **fresh, short-lived, per-session secret** that is **never derived from, nor recoverable via, any long-term key material**.

### Classic TLS without PFS

In TLS 1.2 and earlier, a typical RSA key-exchange works as follows:

1. The client generates a *pre-master secret*, encrypts it with the server's **static RSA public key**, and sends the ciphertext to the server.
2. The server decrypts it using its **static RSA private key** to obtain the pre-master secret.
3. Both sides derive the session's symmetric keys from the pre-master secret.

If the server's long-term RSA private key is later compromised, an adversary who has recorded the encrypted pre-master secrets of past sessions can **decrypt them retroactively**, and thus recover every session key — breaking confidentiality for all recorded traffic.

### TLS with PFS (ephemeral key exchange)

With a PFS-capable key-exchange — such as **DHE** (ephemeral Diffie–Hellman) or **ECDHE** (ephemeral Elliptic-Curve Diffie–Hellman) — the flow is fundamentally different:

1. Both the client and the server **generate an ephemeral key pair** (short-lived) for each session.
2. They exchange the **ephemeral public keys** (inside `ServerKeyExchange` / `ClientKeyExchange` in TLS 1.2, or in the `encrypted_server_extension` / `key_share` in TLS 1.3).
3. Both sides independently compute a **shared secret** via the Diffie–Hellman operation (modular exponentiation for DHE, or elliptic-curve point multiplication for ECDHE).
4. The shared secret is fed into the TLS key-derivation function to produce the session's symmetric keys.

The server's **long-term signature key** (RSA or ECDSA) is used **only to sign the ephemeral parameters**, thereby authenticating the server's identity and preventing man-in-the-middle attacks. It is **not** used to encrypt the pre-master secret.

### Why this guarantees PFS

- The shared secret is the output of a one-way computational problem: the **Discrete Logarithm Problem (DLP)** for DHE, or the **Elliptic-Curve Discrete Logarithm Problem (ECDLP)** for ECDHE.
- An adversary who intercepts the transcript learns only the ephemeral public values (e.g., $g^a \bmod p$ and $g^b \bmod p$). Computing the shared secret $g^{ab} \bmod p$ from these values requires solving the DLP/ECDLP, which is assumed to be computationally infeasible for properly chosen parameters.
- Even if the adversary later obtains the server's **long-term private key**, this key was **only used for the signature** and reveals **nothing** about the ephemeral private exponents $a$ and $b$. Consequently, the adversary cannot recompute the shared secret and cannot decrypt any previously recorded session.

### Formal guarantee

In the random-oracle / computational DLP model, PFS can be formally proven under the **Diffie–Hellman assumption** (or the **ECDH assumption** for ECDHE). Specifically:

> Given $(g, g^a \bmod p, g^b \bmod p)$, computing $g^{ab} \bmod p$ is computationally infeasible.

The server's long-term key $x$ (where $y = g^x \bmod p$) and the signature $s = \text{Sign}_x(\text{params})$ are independent of the ephemeral values $a$ and $b$. Therefore, learning $x$ provides no advantage in computing $g^{ab} \bmod p$.

### TLS 1.3

TLS 1.3 mandates **ephemeral key exchange** (ECDHE is the only option in the standard). The static RSA key-exchange and static DHE are entirely removed. As a result, **all TLS 1.3 connections provide PFS by default**.

## Summary

PFS is achieved by decoupling key agreement from long-term authentication: each session uses independently generated ephemeral key pairs, and the shared secret is derived from the computational hardness of the discrete logarithm problem rather than from any long-lived private key. This ensures that the compromise of long-term keys does not lead to retrospective decryption of recorded sessions.
