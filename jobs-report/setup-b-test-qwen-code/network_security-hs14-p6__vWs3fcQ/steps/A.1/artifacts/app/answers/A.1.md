# Answer to Question A.1: Perfect Forward Secrecy in TLS

## Principle of Perfect Forward Secrecy (PFS)

**Perfect forward secrecy (PFS)** is a property of key exchange protocols that guarantees that the compromise of a long-term secret key (e.g., the server's static private key) does not enable an adversary to decrypt any past or future session traffic.

### Why Static Key Exchange Lacks PFS

In TLS configurations that use static RSA key transport (e.g., `TLS_RSA_*` cipher suites), the client generates a pre-master secret, encrypts it with the server's *static* public key, and sends it to the server. The server decrypts it with its static private key. If that private key is later compromised (or if a pre-master secret captured during a session is exposed), the adversary can decrypt all recorded sessions that used that key. Past sessions are thereby retroactively broken.

### How PFS Is Achieved

PFS is achieved by using **ephemeral key exchange** — specifically, **Diffie–Hellman key agreement** in which the DH (or ECDH) keys are **generated fresh for every single session** and **never derived from or protected by any long-term key**:

1. **Per-session ephemeral keys.** During the TLS handshake, both the client and the server generate a new, random ephemeral key pair (for DHE: $(p, g, x)$ and $(p, g, y)$ with public values $g^x \bmod p$ and $g^y \bmod p$; for ECDHE: random scalars $x, y$ with public points $xG, yG$).

2. **Key agreement without long-term keys.** The shared secret is computed as $g^{xy} \bmod p$ (DHE) or $xyG$ (ECDHE). This value is derived purely from the ephemeral nonces $x$ and $y$. The server's static private key may be used only to *sign* its ephemeral public parameter (in DHE_RSA or ECDHE_RSA), providing authentication but not participating in the shared-secret derivation.

3. **Ephemeral keys are discarded.** As soon as the session ends, the ephemeral private keys $x$ and $y$ are permanently erased from memory. No persistent artifact remains from which the session's shared secret can be reconstructed.

### Formal Guarantee

Let $\mathit{lsk}$ denote the server's long-term static private key, and let $s_1, s_2, \ldots$ denote individual session shared secrets. PFS asserts:

$$
\forall i : \Pr\big[S \text{ computes } s_i \mid \mathit{lsk} \text{ is known to adversary}\big] \approx 0
$$

In other words, even if an adversary obtains $\mathit{lsk}$, the probability of computing any past session key $s_i$ is negligible — because each $s_i$ depends solely on independently chosen ephemeral nonces, whose discrete-log (or elliptic-curve discrete-log) hardness ensures they cannot be recovered.

### TLS Cipher Suites That Provide PFS

The following TLS cipher suites achieve perfect forward secrecy:

| Key Exchange | TLS Cipher Suite Examples |
|---|---|
| DHE (finite-field DH) | `TLS_DHE_RSA_WITH_AES_128_GCM_SHA256` |
| ECDHE (elliptic-curve DH) | `TLS_ECDHE_RSA_WITH_AES_256_GCM_SHA384` |

Cipher suites that **do not** provide PFS include any based on static RSA key transport (e.g., `TLS_RSA_WITH_AES_128_GCM_SHA256`) or static ECDH (e.g., `TLS_ECDH_RSA_WITH_AES_128_GCM_SHA256`).

### Summary

Perfect forward secrecy is achieved in TLS by:
- Replacing static key transport with **ephemeral Diffie–Hellman** (DHE or ECDHE) key exchange.
- Generating **unique, random ephemeral key pairs per session**.
- Deriving session shared secrets **independently of long-term keys**.
- **Permanently discarding** ephemeral private keys after the session concludes.

This ensures that compromise of long-term keys reveals nothing about any past or future session keys.
