# Problem 1 – Question D

## Syntax of a nonce‑based MAC scheme
A **nonce‑based Message Authentication Code (MAC)** scheme is a triple of probabilistic polynomial‑time algorithms
\[\Pi = (\mathsf{KGen},\;\mathsf{Tag},\;\mathsf{Vfy}) .\]
Each algorithm is defined as follows.

1. **Key generation**
   \[\mathsf{KGen}(1^\lambda) \rightarrow K .\]
   On input the security parameter \(\lambda\) (written in unary), the algorithm outputs a secret key \(K\) from a key space \(\mathcal{K}_\lambda\).  The distribution of \(K\) is uniform over \(\mathcal{K}_\lambda\).

2. **Tagging**
   \[\mathsf{Tag}(K, N, M) \rightarrow T .\]
   - \(K \in \mathcal{K}_\lambda\) is the secret key.
   - \(N \in \mathcal{N}_\lambda\) is a *nonce* (public, required to be fresh for every use with the same key).  The nonce space \(\mathcal{N}_\lambda\) is typically \(\{0,1\}^{n}\) for some polynomial‑size \(n\).
   - \(M \in \mathcal{M}\) is the message to be authenticated; \(\mathcal{M}\) is an arbitrary (polynomial‑time recognizable) set of bit‑strings.
   - The output \(T \in \mathcal{T}\) is the *tag* (also called MAC).  The algorithm may be deterministic (as in PRF‑based MACs) or may use randomness, but the randomness must be a function of the nonce so that the tag is uniquely determined by \((K,N,M)\).

3. **Verification**
   \[\mathsf{Vfy}(K, N, M, T) \rightarrow \{0,1\} .\]
   The verifier takes the same key, nonce, message and tag and outputs **1** (accept) if the tag is valid and **0** (reject) otherwise.

The public interface of the scheme is therefore the mapping
\[ (K,N,M) \mapsto (T,\; \mathsf{Vfy}(K,N,M,T)). \]

---

## Correctness property
A nonce‑based MAC scheme is **correct** iff for every security parameter \(\lambda\), for every key \(K \gets \mathsf{KGen}(1^\lambda)\), for every nonce \(N \in \mathcal{N}_\lambda\) and for every message \(M \in \mathcal{M}\) we have
\[
\Pr\big[ \mathsf{Vfy}(K,N,M,\mathsf{Tag}(K,N,M)) = 1 \big] = 1 .
\]
The probability is taken over any internal randomness of the algorithms (if any).  In words: **tags produced by the Tag algorithm always verify successfully when the same key, nonce and message are supplied to the Verification algorithm**.

---

## Freshness requirement (nonce property)
For security we additionally require that a legitimate user never re‑uses the same nonce with the same key.  Formally, in any execution of the scheme the sequence of nonces used with a fixed key must be *pairwise distinct*:
\[ \forall i \neq j:\; (N_i = N_j) \implies \text{the two executions are with different keys}. \]
If the scheme is used in an environment where nonces could repeat, the security definition (e.g., strong unforgeability) must be stated under the *nonce‑freshness* condition that the adversary never obtains two tags for the same \((K,N)\) pair.

---

## Summary
- **Algorithms**: \(\mathsf{KGen}\) produces a secret key; \(\mathsf{Tag}\) takes \((K,N,M)\) and outputs a tag; \(\mathsf{Vfy}\) takes \((K,N,M,T)\) and decides acceptance.
- **Correctness**: Tags always verify for the same key, nonce and message.
- **Nonce requirement**: The nonce must be unique per key usage; this uniqueness is essential for the security proofs of nonce‑based MACs (e.g., PRF‑based constructions).