# Problem 1 – Question D

## Syntax of a nonce‑based MAC

A **nonce‑based Message Authentication Code (MAC)** is a triple of probabilistic polynomial‑time algorithms

| Algorithm | Input | Output |
|-----------|-------|--------|
| `KGen(1^k)` | Security parameter \(k\) | Secret key \(K \in \{0,1\}^k\) |
| `Tag_K(N, M)` | Key \(K\), **nonce** \(N\), message \(M\) (where \(N\) is taken from a nonce space \(\mathcal{N}\) and must be fresh for each invocation) | Tag \(\tau \in \mathcal{T}\) |
| `Vfy_K(N, M, \tau)` | Key \(K\), nonce \(N\), message \(M\), tag \(\tau\) | `accept` or `reject` |

The nonce space \(\mathcal{N}\) is typically the set of all strings of a fixed length (e.g., \(\{0,1\}^{n}\) for some \(n\)) and the protocol guarantees that **no pair** \((K,N)\) is ever used twice.

### Correctness (completeness)

For every security parameter \(k\), for every key \(K\) output by `KGen(1^k)`, for every nonce \(N\in \mathcal{N}\) and for every message \(M\) in the message space \(\mathcal{M}\), the following holds:

\[
\Pr\big[\, Vfy_K(N, M, \text{Tag}_K(N,M)) = \text{accept} \big] = 1.
\]

The probability is taken over the randomness used by `Tag_K` (if it is randomized) and any internal randomness of the algorithms.  In other words, an honestly generated tag must always be verified successfully.

### Security notion (strong unforgeability for nonce‑based MACs)

A nonce‑based MAC is **strongly unforgeable under chosen‑message attacks (SUF‑CMA)** if any PPT adversary \(\mathcal{A}\) that receives the secret key \(K\) and oracle access to `Tag_K(·,·)` (the adversary supplies both a nonce and a message for each query) has only negligible advantage in outputting a *new* valid tuple \((N^*,M^*,\tau^*)\) such that:

1. `Vfy_K(N^*,M^*,\tau^*) = accept`, and
2. The pair \((N^*,M^*)\) was never queried to the tag oracle **or** the tuple \((N^*,M^*,\tau^*)\) is different from all tag‑oracle responses.

Formally,
\[
\mathsf{Adv}^{\text{SUF}}_{\Sigma}(\mathcal{A}) = \Pr\big[\text{Forge}\big] \;\le\; \text{negl}(k).
\]

The freshness requirement on the nonce ensures that the adversary cannot simply replay a previously seen tag with the same nonce; the security definition forces the adversary to produce a fresh nonce‑message pair (or a new tag for a previously queried pair), which is infeasible assuming the underlying primitive (e.g., a PRF) is secure.

---

*The above defines the required algorithms, their inputs/outputs, the correctness property, and the standard strong‑unforgeability security condition for a nonce‑based MAC scheme.*
