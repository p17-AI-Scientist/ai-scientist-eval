# Question D – Syntax and Correctness of a Nonce‑Based MAC

A **nonce‑based Message Authentication Code (MAC)** is a family of three probabilistic polynomial‑time (PPT) algorithms indexed by a security parameter \(\lambda\):

1. **Key generation** \(\mathsf{KGen}\):
   \[ \mathsf{KGen}(1^{\lambda}) \;\xrightarrow{\text{PPT}}\; K \in \{0,1\}^k \]
   where \(k = k(\lambda)\) is the length of the secret key.

2. **Tag generation** \(\mathsf{Tag}\):
   \[ \mathsf{Tag}(K, N, M) \;\xrightarrow{\text{PPT}}\; T \in \mathcal{T} \]
   The algorithm takes as input the secret key \(K\), a *nonce* \(N\) drawn from a nonce space \(\mathcal{N}\), and a message \(M\) from the message space \(\mathcal{M}\).  It outputs a tag \(T\) (the MAC).  The nonce must be **fresh** for each use of the same key, i.e. the protocol guarantees that the tuple \((K,N)\) is never repeated.

3. **Verification** \(\mathsf{Vfy}\):
   \[ \mathsf{Vfy}(K, N, M, T) \;\in\; \{\text{accept},\text{reject}\}. \]
   It checks whether \(T\) is a valid tag for \((K,N,M)\) and returns *accept* if and only if the check succeeds.

---

## Correctness property

The scheme must satisfy **perfect correctness** (also called *completeness*): for every security parameter \(\lambda\), for every key \(K \gets \mathsf{KGen}(1^{\lambda})\), for every nonce \(N \in \mathcal{N}\), and for every message \(M \in \mathcal{M}\),

\[
    \Pr\big[\mathsf{Vfy}(K, N, M, \mathsf{Tag}(K, N, M)) = \text{accept}\big] = 1.
\]

The probability is taken over the randomness of the algorithms (if any) and over any internal randomness used by \(\mathsf{Tag}\) (e.g., when the underlying PRF is keyed).  In words: *any tag that is honestly produced by the Tag algorithm must always be accepted by the verification algorithm when the same key, nonce, and message are supplied*.

---

## Remarks on the nonce requirement

* **Freshness guarantee** – The security model (e.g., SUF‑CMA with nonces) assumes that an adversary never sees two queries with the same pair \((K,N)\).  This can be enforced by a monotonic counter, a timestamp with sufficient granularity, or a cryptographically‑secure random value of size large enough to make accidental collisions negligible.
* **Publicness** – The nonce is normally transmitted in clear alongside the tag; the definition places no secrecy requirement on \(N\).
* **Domain** – \(\mathcal{N}\) is usually taken to be a set of bit‑strings of length \(\ell\) (e.g., \(\{0,1\}^{\ell}\)) where \(\ell\) is chosen so that the birthday bound gives a negligible collision probability for the total number of messages the scheme will process.

---

**Summary.**  A nonce‑based MAC consists of \(\mathsf{KGen},\mathsf{Tag},\mathsf{Vfy}\) as defined above, with the additional stipulation that each invocation of \(\mathsf{Tag}\) uses a fresh nonce.  Correctness requires that any honestly generated tag is always accepted by \(\mathsf{Vfy}\).