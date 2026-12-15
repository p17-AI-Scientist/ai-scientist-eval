# Problem 1 – Question D

## Syntax of a nonce‑based MAC
A *nonce‑based message authentication code* (MAC) is a tuple of three probabilistic polynomial‑time algorithms
\[\mathcal{M}= (\text{KGen},\; \text{Tag},\; \text{Vfy})\]
acting on a security parameter \(\lambda\).

| Algorithm | Input | Output | Description |
|-----------|-------|--------|-------------|
| **KGen**  | \(1^{\lambda}\) | a secret key \(K \in \{0,1\}^k\) (with \(k = \operatorname{poly}(\lambda)\)) | Generates a fresh secret key. |
| **Tag**   | \(K,\; M \in \mathcal{X}',\; N \in \mathcal{N}_\lambda\) | a tag \(\tau \in \mathcal{T}\) | Computes an authentication tag on message \(M\) using a *nonce* \(N\). The nonce is **public** and must be *fresh* for each invocation with the same key. |
| **Vfy**   | \(K,\; M,\; N,\; \tau\) | bit \(b\in\{0,1\}\) | Returns \(1\) (accept) iff the tag is valid for the supplied tuple \((M,N)\) under key \(K\); otherwise returns \(0\). |

The nonce space \(\mathcal{N}_\lambda\) is typically a set of bit‑strings of length \(n(\lambda)\) where \(n(\lambda)\) is super‑polynomial in \(\lambda\) (e.g., 96‑ or 128‑bit random values) so that collisions are negligible.

## Correctness (completeness) property
A nonce‑based MAC is *correct* if an honestly generated tag always verifies, regardless of the concrete nonce used (provided the nonce is supplied unchanged to the verifier).  Formally:

> **Correctness.** For every security parameter \(\lambda\), for every key \(K \gets \text{KGen}(1^{\lambda})\), for every message \(M \in \mathcal{X}'\) and for every nonce \(N \in \mathcal{N}_\lambda\),
> \[\Pr\big[\text{Vfy}\big(K, M, N, \text{Tag}(K, M, N)\big) = 1\big] = 1.\]
> The probability is taken over the randomness of \(\text{KGen}\) and \(\text{Tag}\) (if they are randomized).

In words: an honest tag generation followed by verification must always output *accept*.

---

## Remarks on freshness
The definition of a *nonce‑based* MAC typically includes an auxiliary **freshness requirement** in the security model: an adversary is never allowed to query \(\text{Tag}\) twice with the same pair \((M,N)\) under the same key.  This restriction is what distinguishes the construction from a plain MAC; it permits the security proof to rely on the fact that the underlying PRF (or other primitive) is never evaluated on the same input twice.

---

*The above gives the full syntax (the three algorithms and their inputs/outputs) together with the standard correctness/completeness condition for a nonce‑based MAC scheme.*
