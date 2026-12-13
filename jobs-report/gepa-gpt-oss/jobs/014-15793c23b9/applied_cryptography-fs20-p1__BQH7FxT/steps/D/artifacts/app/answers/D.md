# Problem 1 – Question D

## Syntax of a nonce‑based MAC
A **nonce‑based Message Authentication Code (MAC)** is a triple of probabilistic polynomial‑time algorithms
\[\mathsf{KGen},\;\mathsf{Tag},\;\mathsf{Vfy}\]
that operate over the following finite sets:

- Security parameter \(\lambda\in\mathbb{N}\).
- Key space \(\mathcal{K}=\{0,1\}^k\) (typically \(k = \operatorname{poly}(\lambda)\)).
- Message space \(\mathcal{M}=\mathcal{X}'\) (arbitrary finite strings).
- Nonce space \(\mathcal{N}=\{0,1\}^n\) where \(n=\operatorname{poly}(\lambda)\) and a nonce is **never reused** with the same key.
- Tag space \(\mathcal{T}=\mathcal{X}\) (the output of the underlying PRF or hash).

### Algorithms
1. **Key Generation**
   \[K \gets \mathsf{KGen}(1^\lambda)\]
   Outputs a secret key \(K\in\mathcal{K}\).

2. **Tag Generation**
   \[\tau \gets \mathsf{Tag}(K, N, M)\]
   - Input: secret key \(K\), a nonce \(N\in\mathcal{N}\), and a message \(M\in\mathcal{M}\).
   - Output: a tag \(\tau\in\mathcal{T}\).
   The algorithm may be deterministic (e.g. \(\tau = F(K, H(N\|M))\)) or randomized, but the randomness must be a function of the nonce; the same pair \((N,M)\) with the same key must always yield the same tag for correctness.

3. **Verification**
   \[b \gets \mathsf{Vfy}(K, N, M, \tau)\]
   - Input: \(K, N, M, \tau\).
   - Output: boolean \(b\in\{0,1\}\).  The algorithm returns \(1\) (accept) iff the tag is valid for the given key, nonce and message.

The three algorithms are required to run in polynomial time in \(\lambda\) and the length of their inputs.

## Correctness (Soundness) Definition
A nonce‑based MAC is **correct** if for every security parameter \(\lambda\), every key \(K\) produced by \(\mathsf{KGen}(1^\lambda)\), every nonce \(N\in\mathcal{N}\) and every message \(M\in\mathcal{M}\) we have
\[
\Pr\big[\mathsf{Vfy}\big(K, N, M, \mathsf{Tag}(K, N, M)\big)=1\big] = 1.
\]
That is, when the tag is generated *honestly* with the same key and nonce, verification always accepts.

Formally, let the experiment \(\text{Correct}(\lambda)\) be:
1. Sample \(K \gets \mathsf{KGen}(1^\lambda)\).
2. Choose arbitrary \(N\in\mathcal{N}\) and \(M\in\mathcal{M}\) (or let the adversary choose them).
3. Compute \(\tau \gets \mathsf{Tag}(K,N,M)\).
4. Output the value of \(\mathsf{Vfy}(K,N,M,\tau)\).
Correctness holds when \(\Pr[\text{Correct}(\lambda)=1]=1\) for all \(\lambda\).

## Security property (strong unforgeability) – brief statement
While the question only asks for syntax and correctness, note that the usual security notion for a nonce‑based MAC is *strong unforgeability under chosen‑message attacks* (SUF‑CMA) with the additional restriction that the adversary must never repeat a nonce it has previously used.  Formally, an adversary that obtains tags \((N_i, M_i, \tau_i)\) for distinct nonces \(N_i\) must not be able to output a new tuple \((N^*,M^*,\tau^*)\) such that either:
- \(N^*\) is fresh and \(\tau^* = \mathsf{Tag}(K,N^*,M^*)\), or
- \(N^*\) was previously used but \((M^*,\tau^*)\neq (M_i,\tau_i)\) for that nonce.
The probability of such a win must be negligible.

---

**Summary.**
A nonce‑based MAC consists of three PPT algorithms \(\mathsf{KGen},\mathsf{Tag},\mathsf{Vfy}\) that take a secret key, a fresh nonce, and a message, and produce a tag that can be verified.  Correctness requires that a tag produced by \(\mathsf{Tag}\) is always accepted by \(\mathsf{Vfy}\) for the same inputs.  This definition, together with the standard strong‑unforgeability notion, fully characterises a secure nonce‑based MAC scheme.
