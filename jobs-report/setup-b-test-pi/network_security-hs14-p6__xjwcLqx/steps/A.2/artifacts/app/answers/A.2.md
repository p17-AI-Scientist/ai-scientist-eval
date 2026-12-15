# Question A.2: RSA vs. DH Based Key Exchange in TLS

## Fundamental Difference

The core distinction lies in **how the shared secret is established** and **where it originates**:

| Aspect | RSA Key Transport | DH Based Key Exchange |
|---|---|---|
| Secret originates from | **Client** (chooses the pre-master secret) | **Both parties jointly** (via group exponentiation) |
| Transmission method | Asymmetric encryption | Public-value exchange + local computation |
| Authentication | Optional (depends on cipher suite) | Required via signatures on ephemeral keys |
| Forward secrecy | **No** (unless combined with ephemeral keys, which defeats the RSA transport) | **Yes** (when using Ephemeral DH / DHE or ECDHE) |

## RSA Key Transport

The client **chooses** a random pre-master secret $S$, encrypts it using the server's public RSA key $N, e$:

$$
C = S^e \bmod N
$$

The ciphertext $C$ is sent to the server, which decrypts with its private key $d$:

$$
S = C^d \bmod N
$$

Both parties then derive the master secret from $S$. The secret $S$ is **generated solely by the client** and transported over the wire in encrypted form.

**Security basis:** RSA decryption hardness (equivalent to factoring $N = p \cdot q$).

## DH Based Key Exchange

The two parties **jointly compute** the shared secret. A large prime $p$ and generator $g$ are agreed upon (possibly from a predefined group). Each party selects an ephemeral private key:

- Server: $x \xrightarrow{\$} \mathbb{Z}_{p-1}$, publishes $X = g^x \bmod p$
- Client: $y \xrightarrow{\$} \mathbb{Z}_{p-1}$, publishes $Y = g^y \bmod p$

The shared secret is computed **locally** by each party:

$$
s = Y^x \bmod p = X^y \bmod p = g^{xy} \bmod p
$$

No secret value is ever transmitted. The shared secret emerges from the **cross-multiplication** of both parties' contributions.

**Security basis:** Discrete Logarithm Problem (finding $x$ from $g^x \bmod p$ is computationally infeasible).

## Summary

The RSA transport is a **key encapsulation** mechanism: the client picks the secret and ships it encrypted. The DH exchange is a **key agreement** mechanism: neither party dictates the secret; both contribute equally, and the result emerges from jointly available public values. This difference gives DH natural forward secrecy (when used with ephemeral keys), whereas RSA key transport does not.
