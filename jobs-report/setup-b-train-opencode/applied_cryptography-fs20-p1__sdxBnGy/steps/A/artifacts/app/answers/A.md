# Problem 1A — Strong Unforgeability of the PRF-Based MAC

## Scheme Definition

Let $F : \{0,1\}^k \times \mathcal{X} \to \mathcal{T}$ be a PRF. The MAC scheme $\Pi = (\text{KeyGen}, \text{Tag}, \text{Verify})$ is defined as:

- **KeyGen:** Choose $K \xleftarrow{\$} \{0,1\}^k$.
- **Tag($K, M$):** Compute $T = F(K, M)$.
- **Verify($K, M, T$):** Output $1$ iff $T = F(K, M)$; otherwise output $0$.

---

## Security Game (SUF-CMA, No Verification Oracle)

The **strong unforgeability under chosen-message attack** (SUF-CMA) game with a tagging oracle proceeds as follows:

1. **Setup:** The challenger chooses $K \xleftarrow{\$} \{0,1\}^k$.
2. **Query Phase:** The adversary $\mathcal{A}$ may submit messages $M_1, M_2, \dots, M_q \in \mathcal{X}$ to a $\text{Tag}$ oracle and receive $T_i = F(K, M_i)$ for each $i \in \{1, \dots, q\}$. Let $S = \{(M_1, T_1), (M_2, T_2), \dots, (M_q, T_q)\}$ be the set of returned pairs.
3. **Forge:** The adversary outputs a candidate forgery pair $(M^*, T^*) \in \mathcal{X} \times \mathcal{T}$.
4. **Success:** $\mathcal{A}$ wins if and only if:
   - $\text{Verify}(K, M^*, T^*) = 1$ (i.e., $T^* = F(K, M^*)$), **and**
   - $(M^*, T^*) \notin S$ (i.e., the pair is *new* — not identical to any previously returned pair).

The **advantage** of $\mathcal{A}$ is:

$$
\text{Adv}^{\text{SUF-CMA}}_{\Pi}(\mathcal{A}) = \Pr\big[\text{SUF-CMA}^\Pi_{\mathcal{A}}(k) = 1\big],
$$

where the probability is over the choice of $K$ and the random coins of $\mathcal{A}$.

---

## PRF Advantage

For a distinguisher $\mathcal{B}$, let:

$$
\text{Adv}^{\text{PRF}}(\mathcal{B}) = \left|\Pr\big[\mathcal{B}^{F_k(\cdot)} = 1\big] - \Pr\big[\mathcal{B}^{f(\cdot)} = 1\big]\right|,
$$

where $k \xleftarrow{\$} \{0,1\}^k$ and $f : \mathcal{X} \to \mathcal{T}$ is a uniformly random function chosen independently of $k$.

---

## Main Result

> **Theorem.** For every MAC adversary $\mathcal{A}$ making at most $q$ tag queries, there exists a PRF distinguisher $\mathcal{B}$ (with essentially the same running time) such that:
>
> $$
> \text{Adv}^{\text{SUF-CMA}}_{\Pi}(\mathcal{A}) \leq \text{Adv}^{\text{PRF}}(\mathcal{B}) + \frac{1}{|\mathcal{T}|}.
> $$

---

## Proof

We use a standard hybrid argument. Let $\mathsf{Win}$ denote the event that $\mathcal{A}$ succeeds in the SUF-CMA game. We define two worlds:

- **World 0 (real):** The tagging oracle uses $F_K(\cdot)$ for a random key $K$.
- **World 1 (ideal):** The tagging oracle uses a truly random function $f(\cdot) : \mathcal{X} \to \mathcal{T}$.

We write $\Pr[\mathsf{Win}_0]$ and $\Pr[\mathsf{Win}_1]$ for the success probabilities in Worlds 0 and 1, respectively. By definition, $\text{Adv}^{\text{SUF-CMA}}_{\Pi}(\mathcal{A}) = \Pr[\mathsf{Win}_0]$.

By the triangle inequality:

$$
\Pr[\mathsf{Win}_0] \leq \left|\Pr[\mathsf{Win}_0] - \Pr[\mathsf{Win}_1]\right| + \Pr[\mathsf{Win}_1].
$$

We bound each term separately.

### Term 1: $|\Pr[\mathsf{Win}_0] - \Pr[\mathsf{Win}_1]|$

We construct a PRF distinguisher $\mathcal{B}$ that uses $\mathcal{A}$ as a subroutine:

1. $\mathcal{B}$ receives access to an oracle $\mathcal{O}$, which is either $F_K(\cdot)$ for a random $K$ or a random function $f(\cdot)$.
2. $\mathcal{B}$ runs $\mathcal{A}$. Whenever $\mathcal{A}$ queries a message $M_i$, $\mathcal{B}$ forwards the query to $\mathcal{O}$ and returns the response to $\mathcal{A}$.
3. When $\mathcal{A}$ outputs a candidate forgery $(M^*, T^*)$, $\mathcal{B}$ outputs $1$ if $\mathcal{A}$ would win the SUF-CMA game (i.e., if $T^*$ verifies against $M^*$ and $(M^*, T^*) \notin S$), and outputs $0$ otherwise.

In World 0, $\mathcal{B}$'s oracle is $F_K(\cdot)$, so the interaction is exactly the real MAC game, and $\mathcal{B}$ outputs $1$ with probability $\Pr[\mathsf{Win}_0]$. In World 1, $\mathcal{B}$'s oracle is $f(\cdot)$, and $\mathcal{B}$ outputs $1$ with probability $\Pr[\mathsf{Win}_1]$. Thus:

$$
\text{Adv}^{\text{PRF}}(\mathcal{B}) \geq \left|\Pr[\mathsf{Win}_0] - \Pr[\mathsf{Win}_1]\right|.
$$

### Term 2: $\Pr[\mathsf{Win}_1]$

We now bound the success probability in the ideal world, where the oracle is a random function $f$. We claim:

$$
\Pr[\mathsf{Win}_1] \leq \frac{1}{|\mathcal{T}|}.
$$

To see this, consider any (possibly randomized) adversary $\mathcal{A}$. We analyze the two cases for the forgery message $M^*$:

**Case 1: $M^* \in \{M_1, M_2, \dots, M_q\}$ is a previously queried message.**

Suppose $M^* = M_j$ for some $j \in \{1, \dots, q\}$. In World 1, the oracle response satisfies $T_j = f(M_j) = f(M^*)$. For verification to succeed, we must have $T^* = f(M^*) = T_j$. Hence $(M^*, T^*) = (M_j, T_j) \in S$, which means the "new pair" condition fails. Therefore, $\mathcal{A}$ cannot win in this case:

$$
\Pr\big[\mathsf{Win}_1 \;\wedge\; M^* \in \{M_1, \dots, M_q\}\big] = 0.
$$

**Case 2: $M^* \notin \{M_1, M_2, \dots, M_q\}$ is a fresh message.**

Since $f$ is a uniformly random function and $M^*$ was not queried during the query phase, the value $f(M^*)$ is uniformly distributed in $\mathcal{T}$ and is *independent* of all oracle responses $(M_1, f(M_1)), \dots, (M_q, f(M_q))$ seen by $\mathcal{A}$. The adversary's output $(M^*, T^*)$ is determined by its internal state (including its random coins and the oracle responses), so conditioned on $M^*$, the value $T^*$ is fixed by $\mathcal{A}$'s strategy while $f(M^*)$ remains uniform and independent. Thus:

$$
\Pr\big[f(M^*) = T^* \;\big|\; M^* \notin \{M_1, \dots, M_q\}\big] = \frac{1}{|\mathcal{T}|}.
$$

Since Case 1 contributes zero, we obtain:

$$
\Pr[\mathsf{Win}_1] = \Pr\big[\mathsf{Win}_1 \;\wedge\; M^* \notin \{M_1, \dots, M_q\}\big] \leq \frac{1}{|\mathcal{T}|}.
$$

This completes the proof of the bound. $\square$

---

## Summary

The PRF-based MAC $\text{Tag}(K, M) = F(K, M)$ is **strongly unforgeable** in the SUF-CMA model (with only a tagging oracle). The concrete security bound is:

$$
\boxed{\text{Adv}^{\text{SUF-CMA}}_{\Pi}(\mathcal{A}) \leq \text{Adv}^{\text{PRF}}(\mathcal{B}) + \frac{1}{|\mathcal{T}|}}.
$$

The bound has two components:
1. **$\text{Adv}^{\text{PRF}}(\mathcal{B})$:** The cost of distinguishing the PRF from a random function — this is negligible if $F$ is a secure PRF.
2. **$1/|\mathcal{T}|$:** The probability of guessing a valid tag for a fresh message under a random function — this is negligible when the tag space $\mathcal{T}$ is sufficiently large (e.g., $|\mathcal{T}| = 2^{128}$ or $2^{256}$).

**Why this implies strong (not just weak) unforgeability:** In the ideal world, a forgery on a *previously queried* message is impossible, because the random function fixes the tag for any given message. The adversary cannot produce a *new* valid tag $T^* \neq T_j$ for the same message $M_j = M^*$, since verification would then fail. The adversary can only hope to guess the tag for a *fresh* message, which succeeds with probability $1/|\mathcal{T}|$.
