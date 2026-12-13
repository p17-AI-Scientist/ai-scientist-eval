# Problem 1D – Syntax and Correctness of a Nonce-Based MAC

## Syntax

A **nonce-based MAC** scheme is a tuple of three algorithms $(\text{KGen}, \text{Tag}, \text{Vfy})$:

### 1. Key Generation — $\text{KGen}$

$$\text{KGen}(1^\lambda) \;\rightarrow\; K$$

- **Input:** Security parameter $1^\lambda$.
- **Output:** A secret key $K$ drawn from the key space $\mathcal{K}$.

### 2. Tag Generation — $\text{Tag}$

$$\text{Tag}(K, N, M) \;\rightarrow\; t$$

- **Input:** A key $K \in \mathcal{K}$, a nonce $N \in \mathcal{N}$, and a message $M \in \mathcal{M}$.
  - $\mathcal{N}$ is the nonce space.
  - $\mathcal{M}$ is the message space.
- **Output:** A tag $t \in \mathcal{T}$, where $\mathcal{T}$ is the tag space.

The Tag algorithm is typically **randomized**: for the same key, nonce, and message, it may produce different tags across invocations (e.g., by incorporating internal randomness). This distinguishes nonce-based MACs from deterministic ones.

### 3. Verification — $\text{Vfy}$

$$\text{Vfy}(K, N, M, t) \;\rightarrow\; \{0, 1\}$$

- **Input:** A key $K \in \mathcal{K}$, a nonce $N \in \mathcal{N}$, a message $M \in \mathcal{M}$, and a candidate tag $t \in \mathcal{T}$.
- **Output:** A bit — $1$ (accept) if the tag is valid for the given inputs, $0$ (reject) otherwise.

---

## Correctness

A nonce-based MAC scheme $(\text{KGen}, \text{Tag}, \text{Vfy})$ is **correct** if, for every security parameter $\lambda$, every key $K$ output by $\text{KGen}(1^\lambda)$, every nonce $N \in \mathcal{N}$, and every message $M \in \mathcal{M}$, it holds that:

$$\Pr\bigl[ \text{Vfy}(K, N, M, \text{Tag}(K, N, M)) = 1 \bigr] \;=\; 1.$$

In words: **honest usage always succeeds**. If a tag is generated using the correct key, nonce, and message, then re-verifying that same triple $(K, N, M)$ with the produced tag always yields accept.

If the Tag algorithm is deterministic, this condition simplifies to:

$$\text{Vfy}(K, N, M, \text{Tag}(K, N, M)) = 1 \quad \text{for all } K, N, M.$$

If the Tag algorithm is randomized, correctness requires that a tag verified under the exact same randomness would always be accepted — or equivalently, that the verification algorithm accepts any tag that could have been produced by the tag generation algorithm for the same inputs.

---

## Remark on Nonce Uniqueness

Correctness requires that the tag and verification use the **same nonce** — i.e., the tag must be computed as $t = \text{Tag}(K, N, M)$ and verified as $\text{Vfy}(K, N, M, t)$ with that identical $N$. Security (but not correctness) requires that a nonce **never repeats** under the same key. Nonce reuse is permitted by the syntax but violates the scheme's security guarantees.
