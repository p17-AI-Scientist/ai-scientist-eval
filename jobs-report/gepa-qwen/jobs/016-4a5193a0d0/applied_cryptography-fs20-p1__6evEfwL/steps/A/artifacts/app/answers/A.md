# Problem 1A — Strong Unforgeability of PRF-based MAC

## 1. Definitions

### 1.1 Pseudorandom Function (PRF)

Let $F: \{0,1\}^k \times \mathcal{X} \to \mathcal{T}$ be a function family, where $\mathcal{X}$ is the message space and $\mathcal{T}$ is the tag space.

**Definition (PRF Advantage).** Let $B$ be an adversary with access to an oracle $\mathcal{O}$ that is either $F(K, \cdot)$ for $K \xleftarrow{\$} \{0,1\}^k$ or a truly random function $f: \mathcal{X} \to \mathcal{T}$. The PRF advantage of $B$ is

$$\displaystyle \mathrm{Adv}_{F}^{\mathrm{prf}}(B) = \left| \Pr[B^{F(K,\cdot)} = 1 \,|\, K \xleftarrow{\$} \{0,1\}^k] - \Pr[B^{f} = 1] \right|.$$

### 1.2 Strong Unforgeability (SUF-CMA)

**Definition (SUF-CMA security game).** Let $\Pi = (\mathrm{Gen}, \mathrm{Tag})$ be a MAC scheme. The strong unforgeability game between challenger and adversary $A$ proceeds as follows:

1. **Setup.** The challenger runs $K \xleftarrow{\$} \mathrm{Gen}(1^\lambda)$.
2. **Phase 1 (Tagging queries).** $A$ adaptively issues queries $M_i \in \mathcal{X}$. The challenger returns $T_i = \mathrm{Tag}(K, M_i)$. Let $Q = \{(M_1, T_1), \dots, (M_q, T_q)\}$ be the set of all returned pairs.
3. **Forge.** $A$ outputs a pair $(M^*, T^*)$.
4. **Win condition.** $A$ wins if $\mathrm{Ver}(K, M^*, T^*) = \text{accept}$ **and** $(M^*, T^*) \notin Q$.

That is, $A$ wins if it produces **any** valid tag $T^*$ for message $M^*$ such that the **exact pair** $(M^*, T^*)$ was never returned by the tagging oracle. This captures two cases of forgery:
- **Case 1 (New-message):** $M^*$ was never queried (but $(M^*, T^*)$ is a valid tag).
- **Case 2 (Replay + forger):** $M^*$ was previously queried, but $T^* \neq T_i$ where $(M_i, T_i)$ is the previously returned tag (i.e., $A$ produces a *second* valid tag for a previously seen message).

The **SUF-CMA advantage** of $A$ is:
$$\displaystyle \mathrm{Adv}_{\Pi}^{\mathrm{su\text{-}cma}}(A) = \Pr[A \text{ wins the SUF-CMA game}].$$

---

## 2. Proof

### 2.1 Reduction Strategy

We prove the result by a **standard hybrid (game-hopping) argument**. We define two experiments:

- **Experiment $\mathsf{Exp}^0$:** $A$ interacts with the **real PRF** $F(K, \cdot)$. This is exactly the SUF-CMA game played with the actual MAC scheme $\Pi$.
- **Experiment $\mathsf{Exp}^1$:** $A$ interacts with a **truly random function** $f: \mathcal{X} \to \mathcal{T}$.

We show:
1. $|\Pr[A \text{ wins in } \mathsf{Exp}^0] - \Pr[A \text{ wins in } \mathsf{Exp}^1]| \leq \mathrm{Adv}_{F}^{\mathrm{prf}}(B)$ for some adversary $B$.
2. $\Pr[A \text{ wins in } \mathsf{Exp}^1] \leq \frac{1}{|\mathcal{T}|}$.

By the triangle inequality, this yields the desired bound.

### 2.2 Game 0 → Game 1: The PRF Distinguishing Step

We construct an adversary $B$ that distinguishes $F(K, \cdot)$ from a random function by using $A$ as a subroutine.

**Adversary $B^{\mathcal{O}}$:**

1. $B$ receives oracle access to $\mathcal{O}$, where $\mathcal{O}$ is either $F(K, \cdot)$ or a random $f$.
2. $B$ runs $A$.
3. When $A$ issues a tag query $M_i$, $B$ queries its own oracle $\mathcal{O}(M_i)$ and returns the response $T_i$ to $A$.
4. When $A$ outputs a forgery $(M^*, T^*)$, $B$ checks whether $T^*$ is a *valid* tag for $M^*$ under $\mathcal{O}$ (i.e., $T^* = \mathcal{O}(M^*)$):
   - If $T^* = \mathcal{O}(M^*)$, output $1$ ("PRF").
   - If $T^* \neq \mathcal{O}(M^*)$, output $0$ ("Random function").

**Correctness of the reduction.**

Note that $B$'s simulation of the tagging oracle is perfect: when $\mathcal{O} = F(K, \cdot)$, $B$ returns $F(K, M_i)$, which is exactly the real MAC tag; when $\mathcal{O} = f$, $B$ returns $f(M_i)$, which is the random-function tag.

Therefore:
$$\Pr[B^{\mathcal{O}} = 1 \mid \mathcal{O} = F(K, \cdot)] = \Pr[\, T^* = F(K, M^*) \,]$$
$$\Pr[B^{\mathcal{O}} = 1 \mid \mathcal{O} = f] = \Pr[\, T^* = f(M^*) \,]$$

where the probabilities are taken over $K$, the coins of $A$, and the randomness of the oracle, conditioned on $(M^*, T^*)$ not being among the returned pairs.

We now decompose $B$'s output probability in Game 0 as follows. Define the event **Win** as $A$ producing a valid pair $(M^*, T^*)$ with $T^* = F(K, M^*)$ and $(M^*, T^*) \notin Q$ (i.e., $A$'s SUF-CMA win in the real experiment). Define **Collision** as the event that $T^* = F(K, M^*)$ but $(M^*, T^*) \in Q$ (i.e., $B$'s output is $1$ but $A$ did not actually win the SUF-CMA game — a "false positive" for $B$). Then:

$$\Pr[B^{F(K,\cdot)} = 1] = \Pr[\mathrm{Win}] + \Pr[\mathrm{Collision} \text{ and } B=1 \mid \mathrm{Collision}] \cdot \Pr[\mathrm{Collision}]$$

But note: when $(M^*, T^*) \in Q$, the tag $T^*$ must have been returned by the oracle earlier (i.e., $T^* = F(K, M^*)$ was output on some query). In this case, $B$ will indeed output $1$ because $T^* = \mathcal{O}(M^*)$. So:

$$\Pr[B^{F(K,\cdot)} = 1] = \mathrm{Adv}_{\Pi}^{\mathrm{su\text{-}cma}}(A) + \Pr[\, T^* = F(K, M^*) \text{ and } (M^*, T^*) \in Q \,].$$

By the standard hybrid argument:

$$\mathrm{Adv}_{F}^{\mathrm{prf}}(B) = \left| \Pr[B^{F(K,\cdot)} = 1] - \Pr[B^{f} = 1] \right| \geq \left| \mathrm{Adv}_{\Pi}^{\mathrm{su\text{-}cma}}(A) - \Pr[B^{f} = 1] \right|.$$

This is the key inequality.

### 2.3 Game 1 Analysis: Random Function

Now we bound $\Pr[B^{f} = 1]$, which equals $\Pr[T^* = f(M^*)]$.

When $\mathcal{O} = f$ is a truly random function, each query $f(M_i)$ returns an independent, uniformly distributed tag in $\mathcal{T}$ (with probability 1, no collisions among the $q$ queried points, since $q$ is polynomial and $|\mathcal{T}|$ is exponential — though the bound holds even without this assumption).

Consider the adversary's output $(M^*, T^*)$:

- If $M^*$ was never queried ($M^* \notin \{M_1, \dots, M_q\}$): then $f(M^*)$ is independent of everything $A$ has seen, and is uniformly distributed over $\mathcal{T}$. Thus $\Pr[T^* = f(M^*)] \leq \frac{1}{|\mathcal{T}|}$.
- If $M^*$ was queried ($M^* = M_i$ for some $i$): then $f(M^*) = f(M_i) = T_i$ is known to $A$. For $B$ to output $1$, we need $T^* = f(M^*) = T_i$. But the SUF-CMA win condition requires $(M^*, T^*) \notin Q$, so $T^* \neq T_i$. Hence, in this case $B^{f}$ can **never** output $1$ — the event is impossible. (Even if we relax the win condition and only ask for $T^* = f(M^*)$, the probability is still $\leq \frac{1}{|\mathcal{T}|}$ since $A$ has no information about $f(M^*)$ beyond the known tag, and cannot guess another valid tag unless $T^* = T_i$.)

In either case:

$$\Pr[B^{f} = 1] \leq \frac{1}{|\mathcal{T}|}.$$

### 2.4 Final Security Bound

Substituting into the inequality from Section 2.2:

$$\mathrm{Adv}_{F}^{\mathrm{prf}}(B) \geq \left| \mathrm{Adv}_{\Pi}^{\mathrm{su\text{-}cma}}(A) - \Pr[B^{f} = 1] \right| \geq \mathrm{Adv}_{\Pi}^{\mathrm{su\text{-}cma}}(A) - \frac{1}{|\mathcal{T}|}.$$

Rearranging:

$$\boxed{\displaystyle \mathrm{Adv}_{\Pi}^{\mathrm{su\text{-}cma}}(A) \leq \mathrm{Adv}_{F}^{\mathrm{prf}}(B) + \frac{1}{|\mathcal{T}|}}$$

### 2.5 Interpretation of the Bound

- $\mathrm{Adv}_{F}^{\mathrm{prf}}(B)$ is the advantage of the PRF distinguisher $B$. For a secure PRF, this is **negligible** in the security parameter.
- $\frac{1}{|\mathcal{T}|}$ is the probability of randomly guessing a valid tag. For a secure MAC, $|\mathcal{T}|$ is exponentially large (e.g., $2^{128}$), so this is **negligible**.
- Therefore, $\mathrm{Adv}_{\Pi}^{\mathrm{su\text{-}cma}}(A)$ is negligible, proving that the PRF-based MAC scheme is strongly unforgeable.

### 2.6 Complexity of Adversary $B$

Adversary $B$ makes exactly as many oracle queries as $A$ makes tag queries. $B$'s additional work consists of running $A$ and comparing tags for equality, which is polynomial in $|A|$'s running time and the size of the tag space. Thus, if $A$ runs in time $t$ and makes $q$ queries, then $B$ runs in time $t + \mathrm{poly}(q, |\mathcal{T}|)$ and makes $q$ queries.

---

## 3. Summary

The MAC scheme $\mathrm{Tag}(K, M) = F(K, M)$ obtained by directly using a secure PRF is **strongly unforgeable under chosen-message attack (SUF-CMA)**. The concrete security bound is:

$$\mathrm{Adv}_{\mathrm{MAC}}^{\mathrm{su\text{-}cma}}(A) \leq \mathrm{Adv}_{F}^{\mathrm{prf}}(B) + \frac{1}{|\mathcal{T}|}$$

where $B$ is a PRF distinguisher constructed from $A$ with essentially the same running time and number of oracle queries.
