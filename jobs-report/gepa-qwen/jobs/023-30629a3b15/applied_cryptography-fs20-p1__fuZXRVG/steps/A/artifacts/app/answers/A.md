# Problem 1A: Proof of Strong Unforgeability for PRF-Based MAC

## Formal Setup

Let $F : \{0,1\}^k \times \mathcal{X} \rightarrow \mathcal{T}$ be a pseudorandom function (PRF).
The MAC scheme $\Pi = (\mathsf{KeyGen}, \mathsf{Tag}, \mathsf{Verify})$ is defined as follows:

- $\mathsf{KeyGen}$: choose $K \xleftarrow{\$} \{0,1\}^k$; output $K$.
- $\mathsf{Tag}(K, M) = F(K, M)$ for $M \in \mathcal{X}$.
- $\mathsf{Verify}(K, M, T)$: output $1$ if and only if $T = F(K, M)$.

## Definitions

### Strong Unforgeability under Chosen-Message Attack (SUF-CMA)

The SUF-CMA security game $\mathsf{SufGame}_{\Pi, A}$ between challenger and adversary $A$ proceeds as follows:

1. Challenger computes $K \xleftarrow{\$} \{0,1\}^k$ and sets $\mathsf{H} = \varnothing$.
2. Adversary $A$ has adaptive access to the $\mathsf{Tag}(K, \cdot)$ oracle. For each query $M_i \in \mathcal{X}$, the challenger returns $T_i = F(K, M_i)$ and appends $(M_i, T_i)$ to the history set $\mathsf{H}$.
3. After making $q$ queries, $A$ outputs a pair $(M^*, T^*)$.
4. $A$ **wins** if and only if:
   - (a) $\mathsf{Verify}(K, M^*, T^*) = 1$ (i.e., $T^* = F(K, M^*)$), **and**
   - (b) $(M^*, T^*) \notin \mathsf{H}$.

The advantage of $A$ is defined as:
$$\mathsf{Adv}_{\Pi}^{\mathsf{su-cma}}(A) = \Pr\left[A \text{ wins in } \mathsf{SufGame}_{\Pi, A}\right].$$

### PRF Advantage

The PRF advantage of a distinguisher $B$ is:
$$\mathsf{Adv}_{F}^{\mathsf{prf}}(B) = \left|\Pr\left[B^{F(K,\cdot)} \Rightarrow 1\right] - \Pr\left[B^{R} \Rightarrow 1\right]\right|,$$
where $K \xleftarrow{\$} \{0,1\}^k$, $R : \mathcal{X} \rightarrow \mathcal{T}$ is chosen uniformly at random from the set of all functions, and $B$ has oracle access.

## Theorem

For any SUF-CMA adversary $A$ making at most $q$ queries to the $\mathsf{Tag}$ oracle, there exists a PRF distinguisher $B$ making at most $q + 1$ queries to its oracle such that:
$$\mathsf{Adv}_{\Pi}^{\mathsf{su-cma}}(A) \leq \mathsf{Adv}_{F}^{\mathsf{prf}}(B) + \frac{1}{|\mathcal{T}|}.$$

## Proof

We prove the theorem using a game-hopping argument with three games.

---

### Game 0: The Real MAC Game (SUF-CMA)

This is exactly the SUF-CMA game defined above. Adversary $A$ interacts with the $\mathsf{Tag}(K, \cdot) = F(K, \cdot)$ oracle and outputs $(M^*, T^*)$. $A$ wins when $T^* = F(K, M^*)$ and $(M^*, T^*) \notin \mathsf{H}$.

$$\Pr[A \text{ wins Game 0}] = \mathsf{Adv}_{\Pi}^{\mathsf{su-cma}}(A).$$

---

### Game 1: The Random-Function MAC Game

Replace the PRF $F(K, \cdot)$ with a truly random function $R : \mathcal{X} \rightarrow \mathcal{T}$. The game is identical to Game 0, except that:
- The $\mathsf{Tag}$ oracle computes $T_i = R(M_i)$.
- Validity is checked as $T^* = R(M^*)$.

In this game, $R$ is a uniformly random function. We analyze the winning probability:

- **Case 1:** $M^*$ was queried during the oracle phase. Then $R(M^*)$ was already revealed as some tag $T_j$. Since $R$ is deterministic, $R(M^*) = T_j$. If $T^* = T_j$, then $(M^*, T^*) = (M_j, T_j) \in \mathsf{H}$, so condition (b) fails. If $T^* \neq T_j$, then $T^* \neq R(M^*)$, so condition (a) fails. Thus, $A$ **cannot win** when $M^*$ was previously queried.

- **Case 2:** $M^*$ was not queried. Then $R(M^*)$ is uniformly distributed over $\mathcal{T}$, independent of all information revealed to $A$ (since $R$ evaluates to independent uniform values on unqueried points). Therefore:
  $$\Pr\left[T^* = R(M^*)\right] = \frac{1}{|\mathcal{T}|}.$$
  Additionally, since $M^*$ was not queried, $(M^*, T^*) \notin \mathsf{H}$ holds automatically for any $T^*$.

Combining these cases:
$$\Pr[A \text{ wins Game 1}] \leq \frac{1}{|\mathcal{T}|}.$$

---

### Game-Hopping Bound (Game 0 $\rightarrow$ Game 1)

We construct a PRF distinguisher $B$ that perfectly simulates the MAC game for $A$ and relates $A$'s winning probability directly to $B$'s distinguishing advantage:

**Adversary $B^{(\cdot)}$ (oracle is either $F(K, \cdot)$ or $R$):**

1. $B$ runs $A$.
2. When $A$ queries $M_i$, $B$ queries its own oracle on $M_i$, receives $t_i$, records $(M_i, t_i)$ in a history set $\mathsf{H}$, and returns $t_i$ to $A$.
3. When $A$ outputs $(M^*, T^*)$:
   - If $(M^*, T^*) \in \mathsf{H}$, $B$ outputs $0$ (a forgery cannot be valid because it is not new).
   - Otherwise, $B$ queries its oracle on $M^*$, receiving $t^*$, and checks whether $T^* = t^*$.
     - If $T^* = t^*$, $B$ outputs $1$ (guessing that the oracle is $F(K, \cdot)$).
     - If $T^* \neq t^*$, $B$ outputs $0$ (guessing that the oracle is $R$).

**Analysis of $B$'s behavior:**

- When the oracle is $F(K, \cdot)$: $B$ perfectly simulates Game 0 for $A$. The history set $\mathsf{H}$ contains exactly the same pairs as the MAC game, and the oracle $F(K, \cdot)$ returns exactly the tags returned by the MAC's $\mathsf{Tag}$ oracle. $B$ outputs $1$ if and only if $T^* = F(K, M^*)$ **and** $(M^*, T^*) \notin \mathsf{H}$, which is exactly when $A$ wins Game 0. Hence:
  $$\Pr\left[B^{F(K,\cdot)} \Rightarrow 1\right] = \Pr[A \text{ wins Game 0}] = \mathsf{Adv}_{\Pi}^{\mathsf{su-cma}}(A).$$

- When the oracle is $R$: $B$ perfectly simulates Game 1 for $A$. Similarly:
  $$\Pr\left[B^{R} \Rightarrow 1\right] = \Pr[A \text{ wins Game 1}].$$

**Deriving the bound:**

From the chain of equalities and inequalities above:
$$\begin{aligned}
\mathsf{Adv}_{\Pi}^{\mathsf{su-cma}}(A) &= \Pr\left[B^{F(K,\cdot)} \Rightarrow 1\right] \\
&= \Pr\left[B^{R} \Rightarrow 1\right] + \left(\Pr\left[B^{F(K,\cdot)} \Rightarrow 1\right] - \Pr\left[B^{R} \Rightarrow 1\right]\right) \\
&\leq \Pr\left[B^{R} \Rightarrow 1\right] + \left|\Pr\left[B^{F(K,\cdot)} \Rightarrow 1\right] - \Pr\left[B^{R} \Rightarrow 1\right]\right| \\
&= \Pr[A \text{ wins Game 1}] + \mathsf{Adv}_{F}^{\mathsf{prf}}(B) \\
&\leq \frac{1}{|\mathcal{T}|} + \mathsf{Adv}_{F}^{\mathsf{prf}}(B).
\end{aligned}$$

This completes the proof. $\square$

---

### Query Complexity

Adversary $B$ makes $q$ queries to simulate the MAC oracle responses for $A$'s queries, plus one additional query to verify $A$'s forgery output $(M^*, T^*)$ (performed when $(M^*, T^*) \notin \mathsf{H}$). Thus, $B$ makes at most $q + 1$ queries to its oracle.

### Remark on Strong vs. Ordinary Unforgeability

For this **deterministic** MAC scheme, strong unforgeability and ordinary unforgeability are equivalent: each message $M$ has exactly one valid tag $F(K, M)$. Therefore, if $A$ reuses a previously queried message $M_i$, producing a different tag $T' \neq F(K, M_i)$ yields an invalid tag, providing no advantage over the ordinary unforgeability notion. The $1/|\mathcal{T}|$ term accounts for the residual probability that $A$ guesses a valid tag for a fresh message when the oracle is a random function.
