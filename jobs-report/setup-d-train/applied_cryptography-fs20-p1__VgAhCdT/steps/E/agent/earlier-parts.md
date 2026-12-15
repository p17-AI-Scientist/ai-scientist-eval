# Earlier parts of this exam question

This question has earlier parts, already answered. The parts below were judged relevant to the part you are answering now. Each gives that part's question and the answer that was submitted for it. The problem setup they establish applies to your part too. Earlier parts not shown were judged irrelevant; do not assume they did not exist.

## Earlier part 1

You are taking a written university "Applied Cryptography" exam.

# Problem 1 (25 points)

## Problem context

This question is about PRFs and nonce-based MAC algorithms.

## Question A (6 points)

One can construct a MAC scheme from a PRF $F : \{0, 1\}^k \times \mathcal{X} \rightarrow \mathcal{T}$ by defining the Tag algorithm as follows: for $K \in \{0, 1\}^k$ and $M \in \mathcal{X}$, define $\text{Tag}(K, M) = F(K, M)$. Give a sketch proof that the resulting scheme is strongly unforgeable, stating a concrete security bound on the advantage of a MAC adversary $A$ in terms of the PRF advantage of a related adversary $B$. (You may use a security model in which the MAC adversary does not have access to a verification oracle.)

## How to submit

Write your complete answer to `/app/answers/A.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 1

# Problem 1A — Strong Unforgeability of PRF-Based MAC

## Scheme Definition

Let $F: \{0, 1\}^k \times \mathcal{X} \rightarrow \mathcal{T}$ be a pseudorandom function. The MAC scheme $\Pi = (\text{KeyGen}, \text{Tag}, \text{Verify})$ is defined as:

- **KeyGen**: Sample $K \xleftarrow{R} \{0, 1\}^k$.
- **Tag**$(K, M) = F(K, M)$ for $M \in \mathcal{X}$.
- **Verify**$(K, M, t) = 1 \iff t = F(K, M)$.

---

## Strong Unforgeability (SUF) Game

The adversary $\mathcal{A}$ interacts with a tag oracle and then outputs a candidate forgery. Formally:

1. The challenger chooses $K \xleftarrow{R} \{0, 1\}^k$.
2. $\mathcal{A}$ may query a tag oracle $\mathcal{O}$ on messages $m_1, m_2, \dots, m_q \in \mathcal{X}$ and receives $t_i = F(K, m_i)$ for each $i \in \{1, \dots, q\}$.
3. $\mathcal{A}$ outputs a pair $(m^*, t^*)$.
4. $\mathcal{A}$ **wins** if:
   - (Correctness) $t^* = F(K, m^*)$, and
   - (Newness) $(m^*, t^*) \notin \{(m_1, t_1), \dots, (m_q, t_q)\}$.

The advantage of $\mathcal{A}$ against strong unforgeability is:
$$
\operatorname{Adv}_{\Pi}^{\text{suf}}(\mathcal{A}) = \Pr\bigl[\mathcal{A} \text{ wins the above game}\bigr],
$$
where the probability is over the random choice of $K$ and the randomness of $\mathcal{A}$.

---

## PRF Security Definition

Let $F$ be a keyed function family. A distinguisher $\mathcal{B}$ interacts with an oracle $\mathcal{O}$ that is either:

- **Real**: $\mathcal{O}(\cdot) = F(K, \cdot)$ for a uniform random $K \in \{0, 1\}^k$, or
- **Random**: $\mathcal{O}(\cdot) = R(\cdot)$, where $R: \mathcal{X} \to \mathcal{T}$ is chosen uniformly from all functions.

The advantage of $\mathcal{B}$ is:
$$
\operatorname{Adv}_{F}^{\text{prf}}(\mathcal{B}) = \bigl| \Pr[\mathcal{B}^{F(K,\cdot)} = 1] - \Pr[\mathcal{B}^{R(\cdot)} = 1] \bigr|.
$$

---

## Theorem (Concrete Security Bound)

Let $\mathcal{A}$ be any adversary that makes at most $q$ tag-oracle queries and runs in time $T$. There exists a PRF distinguisher $\mathcal{B}$ such that:

$$
\operatorname{Adv}_{\Pi}^{\text{suf}}(\mathcal{A}) \;\le\; \operatorname{Adv}_{F}^{\text{prf}}(\mathcal{B}) \;+\; \frac{1}{|\mathcal{T}|}.
$$

---

## Proof

We prove the theorem by a **reduction**: we construct a PRF distinguisher $\mathcal{B}$ from an adversary $\mathcal{A}$ and relate their advantages.

### Construction of $\mathcal{B}$

$\mathcal{B}$ has access to an oracle $\mathcal{O}$ that is either $F(K, \cdot)$ or $R(\cdot)$. $\mathcal{B}$ simulates the SUF MAC game for $\mathcal{A}$ as follows:

1. **Query phase.** When $\mathcal{A}$ issues a tag-query on message $m$, $\mathcal{B}$ queries its own oracle $\mathcal{O}(m)$ and returns the result $t = \mathcal{O}(m)$ to $\mathcal{A}$. $\mathcal{B}$ maintains a list $\mathcal{Q} = \{(m_1, t_1), \dots, (m_q, t_q)\}$ of all oracle responses.

2. **Guess phase.** When $\mathcal{A}$ outputs a candidate forgery $(m^*, t^*)$, $\mathcal{B}$ queries $\mathcal{O}(m^*)$ and obtains $t' = \mathcal{O}(m^*)$.

3. **Output.** If $t' = t^*$, $\mathcal{B}$ outputs $1$ (guessing "real"). Otherwise, $\mathcal{B}$ outputs $0$ (guessing "random").

$\mathcal{B}$ makes exactly the same queries as $\mathcal{A}$ (plus one additional query on $m^*$), so $\mathcal{B}$ runs in roughly the same time as $\mathcal{A}$ (up to negligible overhead).

### Case 1: The oracle is $F(K, \cdot)$ (Real World)

When $\mathcal{O} = F(K, \cdot)$, $\mathcal{B}$'s simulation is **identical** to the real SUF MAC game. In this case:

$$
\Pr[\mathcal{B}^{F(K,\cdot)} = 1] \;=\; \Pr\bigl[\mathcal{O}(m^*) = t^* \;\big|\; \mathcal{O} = F(K,\cdot)\bigr] \;=\; \operatorname{Adv}_{\Pi}^{\text{suf}}(\mathcal{A}).
$$

The equality holds because $\mathcal{B}$ outputs $1$ precisely when $t^* = F(K, m^*)$, and the newness condition $(m^*, t^*) \notin \mathcal{Q}$ is a property of $\mathcal{A}$'s output, which is independent of $\mathcal{B}$'s internal logic — the event "$\mathcal{A}$ wins" is exactly the event that $\mathcal{B}$ outputs $1$.

### Case 2: The oracle is $R(\cdot)$ (Random World)

When $\mathcal{O} = R(\cdot)$, where $R: \mathcal{X} \to \mathcal{T}$ is a truly random function, we bound the probability that $\mathcal{B}$ outputs $1$.

$\mathcal{B}$ outputs $1$ if and only if $R(m^*) = t^*$. We consider two cases for $m^*$:

- **Case 2a: $m^* \in \{m_1, \dots, m_q\}$.** Suppose $m^* = m_i$ for some $i$. Then $R(m^*) = R(m_i) = t_i$. For $\mathcal{B}$ to output $1$, we need $t^* = t_i$. But the newness condition requires $(m^*, t^*) \notin \mathcal{Q}$. Since $(m_i, t_i) \in \mathcal{Q}$, and $(m^*, t^*) = (m_i, t_i)$, the pair is not new. Thus, $\mathcal{A}$ cannot win in this subcase, and $\mathcal{B}$ outputs $1$ with probability $0$.

- **Case 2b: $m^* \notin \{m_1, \dots, m_q\}$.** Since $R$ is a truly random function and $m^*$ was never queried, $R(m^*)$ is uniformly distributed in $\mathcal{T}$ and independent of $R(m_1), \dots, R(m_q)$. Therefore, for any (possibly adversarially chosen) $t^*$:
  $$
  \Pr\bigl[R(m^*) = t^*\bigr] = \frac{1}{|\mathcal{T}|}.
  $$

Combining these two cases:
$$
\Pr[\mathcal{B}^{R(\cdot)} = 1] \;\le\; \frac{1}{|\mathcal{T}|}.
$$

The key distinction from *weak* unforgeability is that in the **strong** setting, outputting a new tag for a *previously queried* message does not constitute a valid forgery. This eliminates Case 2a as a possibility and yields the tighter bound of $1/|\mathcal{T}|$ rather than $q/|\mathcal{T}|$.

### Putting it together

By definition of the PRF advantage:

$$
\operatorname{Adv}_{F}^{\text{prf}}(\mathcal{B}) \;=\; \bigl| \Pr[\mathcal{B}^{F(K,\cdot)} = 1] - \Pr[\mathcal{B}^{R(\cdot)} = 1] \bigr| \;\ge\; \operatorname{Adv}_{\Pi}^{\text{suf}}(\mathcal{A}) - \frac{1}{|\mathcal{T}|}.
$$

Rearranging gives the desired bound:

$$
\boxed{\;\operatorname{Adv}_{\Pi}^{\text{suf}}(\mathcal{A}) \;\le\; \operatorname{Adv}_{F}^{\text{prf}}(\mathcal{B}) \;+\; \frac{1}{|\mathcal{T}|}\;}
$$

### Conclusion

If $F$ is a secure PRF ($\operatorname{Adv}_{F}^{\text{prf}}(\mathcal{B})$ is negligible for all efficient $\mathcal{B}$) and the tag space $\mathcal{T}$ is sufficiently large (so $1/|\mathcal{T}|$ is negligible), then the MAC scheme $\Pi$ is strongly unforgeable under chosen-message attacks, even without access to a verification oracle. $\hfill\square$

## Earlier part 4

## Question D (4 points)

Define the syntax and correctness of a nonce-based MAC scheme in terms of its constituent algorithms (KGen, Tag, Vfy).

## How to submit

Write your complete answer to `/app/answers/D.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 4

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
