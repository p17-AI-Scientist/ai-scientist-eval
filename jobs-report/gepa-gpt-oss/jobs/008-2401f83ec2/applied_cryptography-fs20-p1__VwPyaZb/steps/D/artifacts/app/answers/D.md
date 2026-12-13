# Question D – Syntax and Correctness of a Nonce‑Based MAC Scheme

A **nonce‑based MAC** is a triple of probabilistic polynomial‑time algorithms
\[(\mathsf{KGen},\;\mathsf{Tag},\;\mathsf{Vfy})\]
with the following interfaces.

---
## Syntax (Algorithms and their Interfaces)

1. **Key‑generation**
   ```
   K \gets \mathsf{KGen}(1^\lambda)
   ```
   *Input*: security parameter \(\lambda\).  *Output*: a secret key \(K \in \{0,1\}^k\) where \(k\) is polynomial in \(\lambda\).

2. **Tag generation**
   ```
   T \gets \mathsf{Tag}(K, N, M)
   ```
   *Inputs*:
   - secret key \(K\),
   - a **nonce** \(N\) drawn from a nonce space \(\mathcal{N}\) (typically \(\{0,1\}^{n}\) with \(n\) large enough),
   - a message \(M\) from the message space \(\mathcal{M}\).
   *Output*: a tag \(T\) in the tag space \(\mathcal{T}\).
   The sender must ensure that each call to \(\mathsf{Tag}\) uses a fresh (never‑reused) nonce \(N\).

3. **Verification**
   ```
   b \gets \mathsf{Vfy}(K, N, M, T)
   ```
   *Inputs*: the same key \(K\), a nonce \(N\), a message \(M\), and a purported tag \(T\).
   *Output*: a bit \(b\in\{0,1\}\), where \(b=1\) means *accept* and \(b=0\) means *reject*.
   The verification algorithm is deterministic and runs in polynomial time.

---
## Correctness (Security Requirements)

### 1. Completeness (Honest‑party correctness)
For every security parameter \(\lambda\), for every key \(K\) output by \(\mathsf{KGen}(1^\lambda)\), for every nonce \(N\in\mathcal{N}\) and every message \(M\in\mathcal{M}\),
\[
\mathsf{Vfy}(K, N, M, \mathsf{Tag}(K, N, M)) = 1.
\]
In words: a tag produced by the honest tagging algorithm always verifies.

### 2. Strong Unforgeability under Chosen‑Tag Queries (SUF‑CMA) with Nonce Freshness
Consider an adversary \(\mathcal{A}\) that is given the secret key \(K\) and oracle access to \(\mathsf{Tag}(K,\cdot,\cdot)\).  The oracle enforces the *nonce‑freshness* rule: it never returns a tag for a nonce that has already been queried.  After making at most \(q\) tagging queries, \(\mathcal{A}\) outputs a tuple \((N^*,M^*,T^*)\).
Define the **forge** event as
\[
\mathsf{Vfy}(K, N^*, M^*, T^*) = 1
\quad\text{and}\quad (N^*,M^*) \notin \mathcal{Q},
\]
where \(\mathcal{Q}\) is the set of message–nonce pairs that \(\mathcal{A}\) queried to the Tag oracle.
The scheme is **strongly unforgeable** if for any PPT adversary \(\mathcal{A}\)
\[
\Pr[\text{Forge}] \leq \mathsf{negl}(\lambda).
\]
The freshness requirement ensures that the adversary cannot simply replay a previously seen tag with the same nonce; it must either use a new nonce or a new message (or both).

---
## Remarks on the Nonce Requirement
- The nonce space \(\mathcal{N}\) must be large enough that the probability of an accidental collision among the at most \(q\) nonces used in a protocol run is negligible (e.g., \(|\mathcal{N}| = 2^{n}\) with \(n\) ≥ 128).
- Implementations often generate nonces by a secure random generator or a monotonic counter; the security definition only requires *uniqueness* (not secrecy), but randomness helps avoid accidental reuse.

---
## Summary of the Definition
A nonce‑based MAC scheme consists of three PPT algorithms \((\mathsf{KGen},\mathsf{Tag},\mathsf{Vfy})\) as described above.  Correctness is captured by:
1. **Completeness** – honest tags always verify;
2. **Strong unforgeability** – even with adaptive Tag queries that respect nonce freshness, no PPT adversary can produce a new valid (nonce, message, tag) triple with non‑negligible probability.

These two properties constitute the formal syntax and correctness conditions for a nonce‑based MAC.
