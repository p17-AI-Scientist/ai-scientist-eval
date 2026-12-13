# Problem 1D — Syntax and Correctness of a Nonce-Based MAC

## Syntax

A **nonce-based MAC scheme** $\Pi = (\text{KeyGen}, \text{Tag}, \text{Verify})$ is a tuple of three algorithms defined as follows.

### 1. Key Generation

**Algorithm:** $\text{KeyGen}$

- **Input:** Security parameter $1^\lambda$ (or implicitly a key length $k$).
- **Output:** A secret key $K \xleftarrow{\$} \{0,1\}^k$, or equivalently $K$ sampled from a key space $\mathcal{K}$.

### 2. Tagging Algorithm

**Algorithm:** $\text{Tag}(K, N, M)$

- **Input:**
  - A secret key $K \in \mathcal{K}$.
  - A nonce $N$ drawn from a nonce space $\mathcal{N}$.
  - A message $M$ drawn from a message space $\mathcal{M}$.
- **Output:** A tag $T \in \mathcal{T}$, where $\mathcal{T}$ is the tag space.

The algorithm may be randomized; we write $\text{Tag}_K(N, M)$ to emphasize that $K$ is fixed and the randomness comes from the algorithm's coin flips (if any).

### 3. Verification Algorithm

**Algorithm:** $\text{Verify}(K, N, M, T)$

- **Input:**
  - A secret key $K \in \mathcal{K}$.
  - A nonce $N \in \mathcal{N}$.
  - A message $M \in \mathcal{M}$.
  - A tag $T \in \mathcal{T}$.
- **Output:** A bit $\{0, 1\}$, where $1$ means "accept" (the tag is valid) and $0$ means "reject" (the tag is invalid).

---

## Correctness

A nonce-based MAC scheme $\Pi = (\text{KeyGen}, \text{Tag}, \text{Verify})$ is **correct** if, for every security parameter $\lambda$, every key $K$ output by $\text{KeyGen}(1^\lambda)$, every nonce $N \in \mathcal{N}$, every message $M \in \mathcal{M}$, and every tag $T$ produced by the tagging algorithm, the verification algorithm always accepts:

$$
\Pr\Big[\text{Verify}\big(K, N, M, \text{Tag}(K, N, M)\big) = 1\Big] = 1.
$$

The probability is over the key generation randomness (if any) and any internal randomness of the $\text{Tag}$ algorithm.

In words: **a honestly computed tag on any (key, nonce, message) triple always passes verification.** This is the fundamental sanity condition that any MAC scheme must satisfy. The scheme may also be required to satisfy *perfect correctness* (probability exactly 1) or *statistical correctness* (probability at least $1 - \epsilon(\lambda)$ for some negligible $\epsilon$); we state the exact form required by the scheme, and in most constructions perfect correctness is achieved.

Note that correctness only concerns *valid* tag–message pairs produced by the honest algorithm. It says nothing about invalid tags or about the behavior of $\text{Verify}$ on malformed inputs; those are covered by the *security* (unforgeability) definition, which is defined in a separate game.
