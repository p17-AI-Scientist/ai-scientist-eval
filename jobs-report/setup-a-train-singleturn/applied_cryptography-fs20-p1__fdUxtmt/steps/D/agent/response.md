

**Syntax:**
A nonce-based MAC scheme $\Pi = (\text{KGen}, \text{Tag}, \text{Vfy})$ consists of the following algorithms and associated domains:

1. **Key Generation ($\text{KGen}$):** 
   $\text{KGen}(1^\lambda) \to K$
   Takes the security parameter $\lambda$ as input and outputs a secret key $K$ from a key space $\mathcal{K}$.

2. **Tagging ($\text{Tag}$):** 
   $\text{Tag}(K, N, M) \to T$
   Takes a secret key $K$, a nonce $N$ from a nonce space $\mathcal{N}$, and a message $M$ from a message space $\mathcal{M}$ as input, and outputs a tag $T$ from a tag space $\mathcal{T}$.

3. **Verification ($\text{Vfy}$):** 
   $\text{Vfy}(K, N, M, T) \to \{0, 1\}$
   Takes a secret key $K$, a nonce $N$, a message $M$, and a candidate tag $T$ as input, and outputs $1$ (accept) or $0$ (reject).

**Correctness:**
A nonce-based MAC scheme $\Pi$ is correct if, for every security parameter $\lambda \in \mathbb{N}$, every key $K$ output by $\text{KGen}(1^\lambda)$, every valid nonce $N \in \mathcal{N}$, and every message $M \in \mathcal{M}$, the verification of a tag generated with that specific nonce and message always succeeds. Formally, the scheme satisfies:
$$
\Pr_{K \leftarrow \text{KGen}(1^\lambda)}\left[ \text{Vfy}(K, N, M, \text{Tag}(K, N, M)) = 1 \right] = 1
$$
for all $\lambda$, $N$, and $M$. (If $\text{Tag}$ and $\text{Vfy}$ are deterministic algorithms, the probability notation may be omitted and the equality holds deterministically.)