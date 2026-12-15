# Question A.1: Perfect Forward Secrecy in TLS

## Principle of Perfect Forward Secrecy (PFS)

**Perfect Forward Secrecy (PFS)** is a property of key-exchange protocols ensuring that the compromise of a party's long-term private key does not allow an adversary to decrypt past or future TLS session traffic.

## Core Mechanism

PFS is achieved by **decoupling the session key from the server's long-term static key**. This is done through the use of **ephemeral key exchange algorithms** in the TLS handshake:

### 1. Ephemeral Key Exchange

Instead of using a static key exchange (e.g., classic RSA key transport, where the client encrypts a pre-master secret with the server's public key), PFS employs **ephemeral variants**:

- **DHE** (Diffie–Hellman Ephemeral): Both parties generate temporary, one-time-use key pairs and exchange public values. The shared secret is derived via the Diffie–Hellman computation.
- **ECDHE** (Elliptic-Curve Diffie–Hellman Ephemeral): The same principle applied over elliptic-curve groups for improved efficiency.

### 2. Why This Provides PFS

Let $g$ be the generator of a cyclic group $G$ of prime order $q$, and let $h$ be a cryptographic hash function.

In a standard (non-PFS) RSA key transport:
- The client chooses a pre-master secret $S$, encrypts it as $E_{pub}(S)$, and sends it to the server.
- The server decrypts with its long-term private key $d_{RSA}$.
- **If $d_{RSA}$ is later compromised, the adversary can decrypt all past TLS handshakes they recorded, recovering every session key.**

In an Ephemeral Diffie–Hellman exchange (DHE/ECDHE):
- The server generates an **ephemeral** private key $x \xrightarrow{\$} \mathbb{Z}_q$, computes $X = g^x \bmod q$, and signs $X$ with its long-term key to authenticate it.
- The client generates its own ephemeral private key $y \xrightarrow{\$} \mathbb{Z}_q$, computes $Y = g^y \bmod q$, and sends both $Y$ and the computed shared secret $s = Y^x \bmod q$ (symmetrically) to the server.
- The session key is derived from $s$, e.g., $\text{key} = h(s \,\|\, \text{handshake messages})$.
- After the session, **both $x$ and $y$ are discarded**.

### 3. Security Argument

Suppose an adversary records the entire TLS handshake transcript and later obtains the server's long-term static private key $d_{RSA}$:

- The adversary can verify the server's signature on the ephemeral public key $X$, confirming authenticity.
- However, **the adversary cannot compute $s = Y^x \bmod q$** because $x$ was erased after the session.
- Without $x$, the discrete logarithm problem (finding $x$ from $X = g^x \bmod q$) is assumed computationally infeasible for suitably chosen parameters.
- Therefore, the session key remains secure even though the long-term key is compromised.

## Summary

| Aspect | Non-PFS (RSA key transport) | PFS (DHE/ECDHE) |
|---|---|---|
| Session key derived from | Encrypted pre-master secret | Ephemeral DH shared secret |
| Long-term key used in derivation | Yes (decrypts pre-master) | No (only for signing ephemeral keys) |
| Past sessions compromised if long-term key leaks? | **Yes** | **No** |

Thus, PFS guarantees that each TLS session has an independent, short-lived key whose compromise (by loss of the long-term key) does not retroactively break the confidentiality of previous communications.
