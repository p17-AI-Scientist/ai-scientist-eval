# Question D: Syntax and Correctness of a Nonce-Based MAC Scheme

## 1. Formal Definition (Syntax)

A **nonce-based message authentication code (nonce-MAC)** is defined as a tuple of three algorithms $(\mathsf{KGen}, \mathsf{Tag}, \mathsf{Vfy})$ operating over well-defined domains, with the following syntax:

---

### 1.1 Key Generation: $\mathsf{KGen}$

- **Input:** The security parameter $1^\lambda$ (or equivalently, a numeric parameter $\lambda \in \mathbb{N}$).
- **Output:** A secret key $k \in \mathcal{K}$, where $\mathcal{K}$ is the key space.
- **Algorithm:** $\mathsf{KGen}$ is a probabilistic polynomial-time (PPT) algorithm.

$$k \xleftarrow{\$} \mathsf{KGen}(1^\lambda)$$

---

### 1.2 Tag Generation: $\mathsf{Tag}$

- **Input:** A key $k \in \mathcal{K}$, a nonce $n \in \mathcal{N}$, and a message $m \in \mathcal{M}$, where $\mathcal{N}$ is the nonce space and $\mathcal{M}$ is the message space.
- **Output:** A tag (or MAC value) $\tau \in \mathcal{T}$, where $\mathcal{T}$ is the tag space.
- **Algorithm:** $\mathsf{Tag}$ is a PPT algorithm (may be deterministic or randomized, though in practice it is typically deterministic for a given nonce).

$$\tau \xleftarrow{\$} \mathsf{Tag}(k, n, m)$$

---

### 1.3 Verification: $\mathsf{Vfy}$

- **Input:** A key $k \in \mathcal{K}$, a nonce $n \in \mathcal{N}$, a message $m \in \mathcal{M}$, and a tag $\tau \in \mathcal{T}$.
- **Output:** A bit $b \in \{0, 1\}$, where $1$ means "accept" and $0$ means "reject."
- **Algorithm:** $\mathsf{Vfy}$ is a deterministic PPT algorithm.

$$b \leftarrow \mathsf{Vfy}(k, n, m, \tau)$$

---

### 1.4 Notation Summary

| Symbol | Meaning |
|--------|---------|
| $\lambda$ | Security parameter (in unary $1^\lambda$) |
| $k$ | Secret key, sampled from $\mathcal{K}$ |
| $n$ | Nonce, drawn from nonce space $\mathcal{N}$ |
| $m$ | Message, drawn from message space $\mathcal{M}$ |
| $\tau$ | Tag (authentication tag), drawn from tag space $\mathcal{T}$ |
| $b$ | Verification output: $1$ (accept) or $0$ (reject) |

---

## 2. Correctness Definition

A nonce-based MAC $(\mathsf{KGen}, \mathsf{Tag}, \mathsf{Vfy})$ satisfies **perfect correctness** (or **computational correctness**) if for all security parameters $\lambda \in \mathbb{N}$, and for any sequence of distinct nonces $n_1, n_2, \dots, n_q \in \mathcal{N}$ (with $q \geq 0$) paired with messages $m_1, m_2, \dots, m_q \in \mathcal{M}$, the following holds:

### 2.1 Perfect Correctness (No Forgery under Correct Usage)

For every key $k \in \mathcal{K}$ output by $\mathsf{KGen}(1^\lambda)$, and for every index $i \in \{1, \dots, q\}$:

$$\Pr\Big[\, \mathsf{Vfy}\big(k, n_i, m_i, \mathsf{Tag}(k, n_i, m_i)\big) = 1 \,\Big] = 1$$

Here, the probability is over the internal randomness of $\mathsf{KGen}$ and $\mathsf{Tag}$.

In words: *If the key is honestly generated, and each nonce is used at most once, then verifying a freshly generated tag always succeeds.*

### 2.2 Correctness with Distinct Nonces (Nonce-Uniqueness Condition)

The correctness guarantee is conditional on the **nonce uniqueness** (also called nonce non-repetition) requirement:

- Given a key $k \xleftarrow{\$} \mathsf{KGen}(1^\lambda)$,
- For any list of pairs $\{(n_1, m_1), \dots, (n_q, m_q)\}$ where all $n_i$ are **distinct** (i.e., $n_i \neq n_j$ for all $i \neq j$),
- For any index $j \in \{1, \dots, q\}$, let $\tau_j \xleftarrow{\$} \mathsf{Tag}(k, n_j, m_j)$ be a valid tag, then:

$$\Pr\Big[\, \mathsf{Vfy}(k, n_j, m_j, \tau_j) = 1 \,\Big] = 1$$

This is the **only** correctness condition. The scheme makes **no correctness guarantees** when the same nonce is reused with different messages — this is by design. Nonce reuse is a misuse of the scheme, and its consequences (loss of authentication security) are handled by the security definition, not the correctness definition.

### 2.3 Comparison with Standard MACs

| Property | Standard MAC | Nonce-Based MAC |
|----------|-------------|-----------------|
| Nonce required? | No | Yes |
| Correctness | Always holds | Holds only when nonces are distinct |
| Correctness condition | Unconditional | Conditional on nonce uniqueness |

The key distinction: in a standard MAC, $\mathsf{Vfy}(k, m, \mathsf{Tag}(k, m)) = 1$ unconditionally. In a nonce-based MAC, correctness requires the additional invariant that each nonce $n$ is used with at most one message $m$ under the same key $k$.
