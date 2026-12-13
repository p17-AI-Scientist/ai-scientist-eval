# Problem 1A – SUF-CMA Security of PRF-Based MAC

## Scheme

- **Key generation:** Choose $K \xleftarrow{\$} \{0, 1\}^k$.
- **Tag:** $\text{Tag}(K, M) = F(K, M)$, where $F : \{0, 1\}^k \times \mathcal{X} \rightarrow \mathcal{T}$ is a PRF.
- **Verify:** $\text{Vfy}(K, M, t) = [t = F(K, M)]$.

This is a **deterministic** MAC.

---

## Security Definitions

### PRF Advantage

Let $\text{PRF}\text{-Adv}_B(F)$ denote the advantage of adversary $B$ in distinguishing $F(K, \cdot)$ (where $K \xleftarrow{\$} \{0, 1\}^k$) from a truly random function $R : \mathcal{X} \rightarrow \mathcal{T}$:

$$\text{PRF}\text{-Adv}_B(F) \;=\; \bigl| \Pr[B^{F(K,\cdot)} = 1] - \Pr[B^{R(\cdot)} = 1] \bigr|.$$

Here $B$ has oracle access to either $F(K, \cdot)$ or $R(\cdot)$ and outputs a bit.

### Strong Unforgeability under Chosen-Message Attack (SUF-CMA)

In the SUF-CMA game for a deterministic MAC:

1. The challenger chooses $K \xleftarrow{\$} \{0, 1\}^k$.
2. Adversary $A$ receives the key $K$ (or equivalently, has access to a $\text{Tag}(K, \cdot)$ oracle) and may adaptively query $m_1, m_2, \dots, m_q$, receiving $t_i = \text{Tag}(K, m_i)$.
3. $A$ outputs a pair $(m^*, t^*)$.
4. $A$ **wins** if:
   - $\text{Vfy}(K, m^*, t^*) = 1$ (i.e., $t^* = F(K, m^*)$), **and**
   - $(m^*, t^*) \neq (m_i, t_i)$ for all $i = 1, \dots, q$ (the output pair has not been previously produced).

The MAC adversary's advantage is:

$$\text{MAC}\text{-Adv}_A(F) \;=\; \Pr[A \text{ wins the SUF-CMA game}].$$

---

## Main Result

**Theorem.** If $F$ is a secure PRF, then the MAC scheme defined above is SUF-CMA secure, with the following concrete security bound for any adversary $A$ making at most $q$ tag queries:

$$\boxed{\text{MAC}\text{-Adv}_A(F) \;\leq\; \text{PRF}\text{-Adv}_B(F) \;+\; \frac{1}{|\mathcal{T}|}}$$

where $B$ is an adversary constructed from $A$ that makes at most $q + 1$ queries to its oracle, and $|\mathcal{T}|$ is the size of the tag space.

---

## Proof (Game-Hopping)

We prove the theorem using a game-hopping argument with two games.

### Game 0 (Real PRF Experiment)

- The challenger chooses $K \xleftarrow{\$} \{0, 1\}^k$.
- $A$ queries the $\text{Tag}(K, \cdot)$ oracle on messages $m_1, \dots, m_q$ and receives $t_i = F(K, m_i)$ for each $i$.
- $A$ outputs $(m^*, t^*)$.
- $A$ wins if $t^* = F(K, m^*)$ and $(m^*, t^*)$ is new (i.e., $t^* \neq t_i$ for all $i$).

By definition, $\Pr[A \text{ wins in Game 0}] = \text{MAC}\text{-Adv}_A(F)$.

### Game 1 (Random Function Experiment)

- A truly random function $R : \mathcal{X} \rightarrow \mathcal{T}$ is chosen.
- $A$ queries the $\text{Tag}(R, \cdot)$ oracle on messages $m_1, \dots, m_q$ and receives $t_i = R(m_i)$ for each $i$.
- $A$ outputs $(m^*, t^*)$.
- $A$ wins if $t^* = R(m^*)$ and $(m^*, t^*)$ is new.

---

### Step 1: Relating Game 0 and Game 1 via PRF Advantage

Construct an adversary $B$ that distinguishes $F(K, \cdot)$ from a random function $R(\cdot)$:

```
Adversary B^{O(·)}:
  1. L ← empty list  // records (message, tag) pairs
  2. For i = 1, 2, ..., q:
     a. Let m_i ← A's i-th query message
     b. t_i ← O(m_i)
     c. Append (m_i, t_i) to L
     d. Return t_i to A
  3. (m*, t*) ← A's output
  4. If t* ≠ t_i for all (m_i, t_i) ∈ L:
        If t* = O(m*):
            Output 1   // "PRF"
        Else:
            Output 0   // "Random"
     Else:
        Output 0   // tag was already output → not a win
```

**Analysis of $B$:**

- **When $O = F(K, \cdot)$:** $B$'s simulation of $A$ is perfectly identical to Game 0. The oracle answers are $t_i = F(K, m_i)$, which match the real MAC tags. $B$ outputs 1 if and only if $t^* = F(K, m^*)$ and $(m^*, t^*)$ is new — precisely when $A$ wins Game 0. Therefore:

  $$\Pr[B^{F(K,\cdot)} = 1] = \Pr[A \text{ wins in Game 0}].$$

- **When $O = R(\cdot)$:** $B$'s simulation of $A$ is perfectly identical to Game 1. $B$ outputs 1 if and only if $t^* = R(m^*)$ and $(m^*, t^*)$ is new — precisely when $A$ wins Game 1. Therefore:

  $$\Pr[B^{R(\cdot)} = 1] = \Pr[A \text{ wins in Game 1}].$$

Since $B$ makes at most $q + 1$ oracle queries ($q$ from $A$'s queries, plus one additional query for $m^*$ at Step 4), we obtain:

$$\text{PRF}\text{-Adv}_B(F) = \bigl| \Pr[B^{F(K,\cdot)} = 1] - \Pr[B^{R(\cdot)} = 1] \bigr| = \bigl| \Pr[A \text{ wins in Game 0}] - \Pr[A \text{ wins in Game 1}] \bigr|.$$

By the triangle inequality:

$$\Pr[A \text{ wins in Game 0}] \leq \text{PRF}\text{-Adv}_B(F) + \Pr[A \text{ wins in Game 1}]. \tag{1}$$

---

### Step 2: Bounding the Advantage in Game 1

We now upper-bound $\Pr[A \text{ wins in Game 1}]$.

$A$ makes $q$ queries to $R$, obtaining $(m_1, t_1), \dots, (m_q, t_q)$ where $t_i = R(m_i)$.

$A$ then outputs $(m^*, t^*)$. We condition on the position of $m^*$:

**Case 1: $m^* \in \{m_1, \dots, m_q\}$.**

Suppose $m^* = m_j$ for some $j$. The only valid tag for $m^*$ is $t^* = R(m^*) = R(m_j) = t_j$. But $(m^*, t_j) = (m_j, t_j)$ was already output in Step 1, so $(m^*, t^*)$ is **not new**. Thus, $A$ cannot win in this case.

$$\Pr[A \text{ wins} \mid m^* \in \{m_1, \dots, m_q\}] = 0. \tag{2}$$

**Case 2: $m^* \notin \{m_1, \dots, m_q\}$.**

Since $R$ is a random function, $R(m^*)$ is uniformly distributed over $\mathcal{T}$ and is statistically independent of $\{R(m_1), \dots, R(m_q)\}$. The condition that $(m^*, t^*)$ is new requires $t^* \neq t_i$ for all $i$, which is already satisfied by $A$'s choice of $t^*$ (if $t^*$ matched some prior $t_i$, $B$ would output 0 in Step 4).

Given that $t^*$ is some fixed value in $\mathcal{T}$ (chosen by $A$ based on the $q$ prior answers, but independent of $R(m^*)$), the probability that $R(m^*) = t^*$ is at most $1 / |\mathcal{T}|$:

$$\Pr[A \text{ wins} \mid m^* \notin \{m_1, \dots, m_q\}] \leq \frac{1}{|\mathcal{T}|}. \tag{3}$$

Combining (2) and (3):

$$\Pr[A \text{ wins in Game 1}] = \Pr[A \text{ wins} \mid m^* \in \{m_1, \dots, m_q\}] \cdot \Pr[m^* \in \{m_1, \dots, m_q\}] + \Pr[A \text{ wins} \mid m^* \notin \{m_1, \dots, m_q\}] \cdot \Pr[m^* \notin \{m_1, \dots, m_q\}]$$

$$\leq 0 \cdot \Pr[m^* \in \{m_1, \dots, m_q\}] + \frac{1}{|\mathcal{T}|} \cdot \Pr[m^* \notin \{m_1, \dots, m_q\}] \leq \frac{1}{|\mathcal{T}|}. \tag{4}$$

---

### Step 3: Final Bound

Substituting (4) into (1):

$$\text{MAC}\text{-Adv}_A(F) = \Pr[A \text{ wins in Game 0}] \leq \text{PRF}\text{-Adv}_B(F) + \frac{1}{|\mathcal{T}|}.$$

This completes the proof. $\hfill \square$

---

## Remarks

1. **Determinism:** Since the MAC is deterministic, strong unforgeability and weak unforgeability coincide here. If $m^* = m_i$ for some previously queried message, the only valid tag is $t_i = F(K, m_i)$, which was already output — so $(m^*, t^*)$ is never new in that case. The proof above handles this directly in Case 1.

2. **Query complexity of $B$:** The reduction adversary $B$ makes at most $q + 1$ queries (the $q$ queries forwarded from $A$, plus one verification query for $m^*$). The running time of $B$ is essentially the running time of $A$ plus negligible overhead.

3. **Tightness:** The bound is tight up to the $1/|\mathcal{T}|$ term, which represents the best possible success probability in the random function game (information-theoretically optimal guessing).
