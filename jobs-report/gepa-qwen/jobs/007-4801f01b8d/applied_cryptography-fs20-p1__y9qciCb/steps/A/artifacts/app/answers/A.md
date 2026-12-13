# Problem 1A — PRF-Based MAC: Strong Unforgeability Proof

## 1. Definitions

Let $F: \{0,1\}^k \times \mathcal{X} \to \mathcal{T}$ be a pseudorandom function (PRF). The MAC scheme is defined as:

$$\operatorname{Tag}(K, M) = F(K, M), \quad \text{for } K \xleftarrow{\$} \{0,1\}^k, \; M \in \mathcal{X}.$$

### Strong Unforgeability under Chosen-Message Attack (SUF-CMA)

We consider a standard SUF-CMA game between a challenger and an adversary $\mathcal{A}$:

1. The challenger picks $K \xleftarrow{\$} \{0,1\}^k$ and gives $\mathcal{A}$ access to an oracle $\operatorname{Tag}(K, \cdot)$.
2. $\mathcal{A}$ may query the oracle on any messages $M_1, M_2, \ldots$ of its choice and receives $\tau_i = \operatorname{Tag}(K, M_i)$.
3. $\mathcal{A}$ outputs a pair $(M^*, \tau^*)$.
4. $\mathcal{A}$ **wins** if:
   - $\tau^* = \operatorname{Tag}(K, M^*)$ (the tag is valid), **and**
   - $(M^*, \tau^*) \notin \{(M_1, \tau_1), \ldots, (M_q, \tau_q)\}$ (the *pair* is new — this is the *strong* condition).

The **MAC advantage** of $\mathcal{A}$ is:

$$\operatorname{Adv}_{\text{MAC}}^{\text{suf-cma}}(\mathcal{A}) = \Pr\big[\mathcal{A}^{\operatorname{Tag}(K,\cdot)} \to \text{win}\big],$$

where the probability is over the choice of $K$ and the randomness of $\mathcal{A}$.

### PRF Advantage

Let $\mathcal{B}$ be a distinguisher that has access to an oracle $\mathcal{O}$ which is either:
- $F(K, \cdot)$ for $K \xleftarrow{\$} \{0,1\}^k$, or
- $R(\cdot)$, a function chosen uniformly at random from all functions $\mathcal{X} \to \mathcal{T}$.

The **PRF advantage** of $\mathcal{B}$ is:

$$\operatorname{Adv}_{\text{PRF}}(\mathcal{B}) = \big|\Pr[\mathcal{B}^{F(K,\cdot)} = 1] - \Pr[\mathcal{B}^{R(\cdot)} = 1]\big|.$$

---

## 2. Reduction

We construct a PRF distinguisher $\mathcal{B}$ that uses $\mathcal{A}$ as a subroutine.

### Adversary $\mathcal{B}^{\mathcal{O}}$

1. Run $\mathcal{A}$ and respond to its oracle queries as follows:
   - When $\mathcal{A}$ queries message $M_i$, respond with $O(M_i)$ (a query to $\mathcal{B}$'s own oracle).
   - Record all queries $M_1, \ldots, M_q$ and responses $\tau_1, \ldots, \tau_q$.
2. When $\mathcal{A}$ outputs a forgery $(M^*, \tau^*)$, query $O(M^*)$ and let $t^* = O(M^*)$.
3. If $\tau^* = t^*$, output $1$ (guess that $\mathcal{O} = F(K, \cdot)$).
4. Otherwise, output $0$ (guess that $\mathcal{O} = R(\cdot)$).

**Resources of $\mathcal{B}$:** $\mathcal{B}$ makes exactly $q + 1$ oracle queries (the $q$ queries made by $\mathcal{A}$, plus one for $M^*$). $\mathcal{B}$'s running time is essentially the same as $\mathcal{A}$'s (plus negligible overhead for bookkeeping).

---

## 3. Analysis

We analyze $\mathcal{B}$'s behavior in two cases.

### Case 1: Oracle is $F(K, \cdot)$ (the "real" world)

When $\mathcal{O} = F(K, \cdot)$, $\mathcal{B}$'s interaction with $\mathcal{A}$ is identical to $\mathcal{A}$ playing the SUF-CMA game with the real MAC scheme. In this case:

$$\mathcal{B} \text{ outputs } 1 \;\iff\; \tau^* = F(K, M^*).$$

Now, observe a key fact about the SUF-CMA winning condition:

> If $\mathcal{A}$ wins in the SUF-CMA game, then $M^*$ must be a message that was **not** among the queries $M_1, \ldots, M_q$.

**Proof of the claim:** Suppose $M^* = M_j$ for some $j \in \{1, \ldots, q\}$. Then $\tau_j = F(K, M_j) = F(K, M^*)$. For $\mathcal{A}$ to win, we need both $\tau^* = F(K, M^*) = \tau_j$ and $(M^*, \tau^*) \neq (M_j, \tau_j)$. But since $M^* = M_j$ and $\tau^* = \tau_j$, the pair $(M^*, \tau^*)$ is exactly $(M_j, \tau_j)$, which is in the recorded set. Contradiction. $\blacksquare$

Therefore, in the real game, $\mathcal{A}$ can only win if $M^* \notin \{M_1, \ldots, M_q\}$ *and* $\tau^* = F(K, M^*)$. Thus:

$$\Pr[\mathcal{B}^{F(K,\cdot)} = 1] = \operatorname{Adv}_{\text{MAC}}^{\text{suf-cma}}(\mathcal{A}). \tag{1}$$

### Case 2: Oracle is $R(\cdot)$ (the "random" world)

When $\mathcal{O} = R(\cdot)$, the responses to $\mathcal{A}$'s queries are independent uniformly random values in $\mathcal{T}$ (for distinct messages). We again consider whether $M^*$ was queried:

- **If $M^* \in \{M_1, \ldots, M_q\}$:** Then $R(M^*) = R(M_j) = \tau_j$ was already revealed to $\mathcal{A}$. For $\mathcal{B}$ to output $1$, we need $\tau^* = R(M^*) = \tau_j$. This is possible (e.g., $\mathcal{A}$ outputs $\tau^* = \tau_j$), but the pair $(M^*, \tau^*) = (M_j, \tau_j)$ is not new. In the PRF distinguisher $\mathcal{B}$, the forgery need not be *valid in the MAC sense* — $\mathcal{B}$ simply checks whether $\tau^* = R(M^*)$. Since $\mathcal{A}$ knows $\tau_j = R(M_j)$, $\mathcal{A}$ can always output $\tau^* = \tau_j$, and $\mathcal{B}$ will see $\tau^* = R(M^*)$ and output $1$. Hence $\mathcal{B}$ outputs $1$ whenever $M^*$ was queried (assuming $\mathcal{A}$ plays optimally):

  $$\Pr[\mathcal{B}^{R(\cdot)} = 1 \mid M^* \in \{M_1, \ldots, M_q\}] = 1.$$

- **If $M^* \notin \{M_1, \ldots, M_q\}$:** Then $R(M^*)$ is uniformly random in $\mathcal{T}$ and is statistically independent of all values $\mathcal{A}$ has observed (since $R$ is a truly random function and $M^*$ was never queried). Regardless of $\mathcal{A}$'s strategy, the probability that $\tau^* = R(M^*)$ is:

  $$\Pr[\tau^* = R(M^*) \mid M^* \notin \{M_1, \ldots, M_q\}] = \frac{1}{|\mathcal{T}|}.$$

Combining these:

$$\Pr[\mathcal{B}^{R(\cdot)} = 1] = \Pr[M^* \in \{M_i\}_i] \cdot 1 + \Pr[M^* \notin \{M_i\}_i] \cdot \frac{1}{|\mathcal{T}|}. \tag{2}$$

In particular:

$$\Pr[\mathcal{B}^{R(\cdot)} = 1] \geq \Pr[M^* \in \{M_i\}_i].$$

And importantly, the contribution from the case where $M^*$ was never queried is at most $1/|\mathcal{T}|$:

$$\Pr[\mathcal{B}^{R(\cdot)} = 1] = \Pr[M^* \in \{M_i\}_i] + \Pr[M^* \notin \{M_i\}_i] \cdot \frac{1}{|\mathcal{T}|}.$$

---

## 4. Bounding the Advantage

Let us decompose the PRF advantage of $\mathcal{B}$. From equations (1) and (2):

$$\operatorname{Adv}_{\text{PRF}}(\mathcal{B}) = \left| \operatorname{Adv}_{\text{MAC}}^{\text{suf-cma}}(\mathcal{A}) - \Pr[\mathcal{B}^{R(\cdot)} = 1] \right|.$$

Now observe:

$$\Pr[\mathcal{B}^{R(\cdot)} = 1] = \Pr[M^* \in \{M_i\}_i] + \frac{1}{|\mathcal{T}|} \cdot \Pr[M^* \notin \{M_i\}_i].$$

We can bound $\operatorname{Adv}_{\text{MAC}}^{\text{suf-cma}}(\mathcal{A})$ as follows. Let $p = \Pr[M^* \in \{M_i\}_i]$. Then:

$$\Pr[\mathcal{B}^{R(\cdot)} = 1] = p + \frac{1 - p}{|\mathcal{T}|} = \frac{1}{|\mathcal{T}|} + p\left(1 - \frac{1}{|\mathcal{T}|}\right).$$

Now, two subcases:

**Subcase (a):** $\operatorname{Adv}_{\text{MAC}}^{\text{suf-cma}}(\mathcal{A}) \geq \Pr[\mathcal{B}^{R(\cdot)} = 1]$.

Then:
$$\operatorname{Adv}_{\text{PRF}}(\mathcal{B}) = \operatorname{Adv}_{\text{MAC}}^{\text{suf-cma}}(\mathcal{A}) - \Pr[\mathcal{B}^{R(\cdot)} = 1].$$

Thus:
$$\operatorname{Adv}_{\text{MAC}}^{\text{suf-cma}}(\mathcal{A}) \leq \operatorname{Adv}_{\text{PRF}}(\mathcal{B}) + \Pr[\mathcal{B}^{R(\cdot)} = 1] \leq \operatorname{Adv}_{\text{PRF}}(\mathcal{B}) + 1.$$

This bound is trivially true but not useful. We need a tighter argument.

Let me take a cleaner approach using the standard hybrid/switching lemma.

---

## 5. Clean Hybrid Argument

Consider two games:

- **Game 0:** The real SUF-CMA game with oracle $F(K, \cdot)$. $\mathcal{A}$ wins if $(M^*, \tau^*)$ is a valid new pair.
- **Game 1:** An identical game, except the oracle is replaced by $R(\cdot)$. $\mathcal{A}$ wins if $(M^*, \tau^*)$ is a valid new pair.

By the definition of PRF security, for any adversary $\mathcal{A}$, we can construct a distinguisher $\mathcal{B}$ that queries $F(K, \cdot)$ or $R(\cdot)$, simulates the MAC game for $\mathcal{A}$, and outputs $1$ if $\mathcal{A}$ wins:

$$\big|\Pr[\mathcal{A} \text{ wins in Game 0}] - \Pr[\mathcal{A} \text{ wins in Game 1}]\big| \leq \operatorname{Adv}_{\text{PRF}}(\mathcal{B}). \tag{3}$$

Here, $\mathcal{B}$ makes $q+1$ queries (the $q$ MAC queries from $\mathcal{A}$, plus one extra query on $M^*$ to check validity).

Now, in **Game 1** (random function), we bound the probability that $\mathcal{A}$ wins. $\mathcal{A}$ wins if:
1. $M^* \notin \{M_1, \ldots, M_q\}$ (required, as proven above), and
2. $\tau^* = R(M^*)$.

Since $R(M^*)$ is uniformly distributed in $\mathcal{T}$ and independent of all of $\mathcal{A}$'s view (because $M^*$ was never queried):

$$\Pr[\tau^* = R(M^*) \mid M^* \notin \{M_i\}_i] = \frac{1}{|\mathcal{T}|}.$$

Therefore:

$$\Pr[\mathcal{A} \text{ wins in Game 1}] = \Pr[M^* \notin \{M_i\}_i] \cdot \frac{1}{|\mathcal{T}|} \leq \frac{1}{|\mathcal{T}|}. \tag{4}$$

Combining (3) and (4):

$$\begin{aligned}
\operatorname{Adv}_{\text{MAC}}^{\text{suf-cma}}(\mathcal{A}) &= \Pr[\mathcal{A} \text{ wins in Game 0}] \\
&\leq \operatorname{Adv}_{\text{PRF}}(\mathcal{B}) + \Pr[\mathcal{A} \text{ wins in Game 1}] \\
&\leq \operatorname{Adv}_{\text{PRF}}(\mathcal{B}) + \frac{1}{|\mathcal{T}|}.
\end{aligned}$$

---

## 6. Final Security Bound

$$\boxed{\operatorname{Adv}_{\text{MAC}}^{\text{suf-cma}}(\mathcal{A}) \leq \operatorname{Adv}_{\text{PRF}}(\mathcal{B}) + \frac{1}{|\mathcal{T}|}}$$

where $\mathcal{B}$ is a PRF distinguisher that:
- Makes **$q + 1$ queries** to its oracle ($q$ is the number of tag queries made by $\mathcal{A}$),
- Runs in approximately the same time as $\mathcal{A}$,
- And $|\mathcal{T}|$ is the size of the tag space.

This completes the proof that the MAC scheme $\operatorname{Tag}(K, M) = F(K, M)$ is strongly unforgeable under chosen-message attacks, with concrete security reduced to the PRF security of $F$ and the inverse tag-space size.

---

## Summary of Key Points

| Item | Value / Bound |
|------|---------------|
| **MAC scheme** | $\operatorname{Tag}(K, M) = F(K, M)$ |
| **Security notion** | SUF-CMA (strong unforgeability under chosen-message attack) |
| **Concrete bound** | $\operatorname{Adv}_{\text{MAC}}^{\text{suf-cma}}(\mathcal{A}) \leq \operatorname{Adv}_{\text{PRF}}(\mathcal{B}) + \dfrac{1}{|\mathcal{T}|}$ |
| **Number of PRF queries by $\mathcal{B}$** | $q + 1$ (where $q$ is the number of MAC queries by $\mathcal{A}$) |
| **Tag collision bound** | $1/|\mathcal{T}|$ — the probability that $\mathcal{A}$ guesses the tag for a fresh message under a random function |
| **Why $1/|\mathcal{T}|$ and not $q/|\mathcal{T}|$** | Strong unforgeability requires the pair $(M^*, \tau^*)$ to be entirely new. If $M^*$ was previously queried, $\tau^*$ must equal the previously revealed $\tau_i$, making $(M^*, \tau^*)$ the same pair — thus $\mathcal{A}$ cannot forge. Only fresh messages are viable forgery targets, giving a single $1/|\mathcal{T}|$ term rather than a $q/|\mathcal{T}|$ term. |
