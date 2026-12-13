# Problem 1 – Question D

## Syntax of a nonce‑based MAC
A **nonce‑based Message Authentication Code (MAC)** is a triple of probabilistic polynomial‑time algorithms
\[\mathsf{KGen},\;\mathsf{Tag},\;\mathsf{Vfy}\]
with the following signatures:

| Algorithm | Input | Output |
|-----------|-------|--------|
| \(\mathsf{KGen}\) | security parameter \(1^{\lambda}\) | secret key \(K \in \{0,1\}^{k(\lambda)}\) |
| \(\mathsf{Tag}\)  | \(K, N, M\) where \(N \in \mathcal{N}\) is a **nonce**, \(M \in \mathcal{M}\) is the message | tag \(\tau \in \mathcal{T}\) |
| \(\mathsf{Vfy}\)  | \(K, N, M, \tau\) | bit \(b \in \{0,1\}\) (accept = 1, reject = 0) |

*The nonce space* \(\mathcal{N}\) is typically a set of bit strings of a fixed length (e.g., 64‑bit counters or random strings).  The scheme does **not** require the nonce to be secret; it only has to be fresh (never reused with the same key).

The algorithms are required to be deterministic **except** for the possible internal generation of a fresh nonce by the user; the MAC itself does not internally generate randomness.

---

## Correctness definition
Correctness (sometimes called *completeness*) states that a legitimately generated tag is always accepted by the verification algorithm.
Formally, for every security parameter \(\lambda\), for every key \(K \gets \mathsf{KGen}(1^{\lambda})\), for every nonce \(N \in \mathcal{N}\) and every message \(M \in \mathcal{M}\), the following holds:
\[
    \Pr\big[ \mathsf{Vfy}_K(N, M, \mathsf{Tag}_K(N,M)) = 1 \big] = 1.
\]
The probability is taken over any internal randomness of \(\mathsf{KGen}\) (the key) and any randomness that may be used by the environment to choose \(N\) and \(M\).  Because \(\mathsf{Tag}\) and \(\mathsf{Vfy}\) are deterministic given their inputs, the probability is exactly 1.

---\n
## Additional explicit correctness conditions (optional but common)
1. **Domain compatibility** – The output of \(\mathsf{Tag}\) must lie in the tag space \(\mathcal{T}\) and be a valid input for \(\mathsf{Vfy}\).  Formally,
   \[\forall K,N,M:\; \mathsf{Tag}_K(N,M) \in \mathcal{T}.\]
2. **Nonce‑uniqueness requirement** – While not part of *correctness* per se, the security model typically requires that the same pair \((K,N)\) is never used twice.  A correct implementation therefore either:
   - forces the caller to supply a fresh nonce, or
   - internally enforces a monotonic counter.
   The definition of correctness assumes that the supplied nonce satisfies this freshness condition; otherwise the security guarantee (e.g., strong unforgeability) may be broken, but the verification algorithm will still accept the genuine tag.

---

## Summary of the formal definition
A **nonce‑based MAC scheme** \(\Pi = (\mathsf{KGen},\mathsf{Tag},\mathsf{Vfy})\) consists of:

1. \(\mathsf{KGen}(1^{\lambda}) \rightarrow K\) – key generation.
2. \(\mathsf{Tag}_K(N,M) \rightarrow \tau\) – deterministic tag generation using a public nonce \(N\).
3. \(\mathsf{Vfy}_K(N,M,\tau) \rightarrow \{0,1\}\) – deterministic verification that outputs 1 iff \(\tau\) is the tag produced by \(\mathsf{Tag}\) on the same key, nonce, and message.

Correctness:
\[
    \forall \lambda,\; K \gets \mathsf{KGen}(1^{\lambda}),\; \forall N \in \mathcal{N},\; \forall M \in \mathcal{M}:
    \; \mathsf{Vfy}_K(N,M,\mathsf{Tag}_K(N,M)) = 1.
\]
This definition captures the syntax (the three algorithms and their interfaces) and the fundamental functional property that a legitimate tag always verifies.
