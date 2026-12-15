# Problem 1A: Security Proof for PRF-Based MAC

## Scheme Definition

Let $F: \{0, 1\}^k \times \mathcal{X} \to \mathcal{T}$ be a secure pseudorandom function (PRF).
The MAC scheme $\Pi = (\text{KeyGen}, \text{Tag}, \text{Verify})$ is defined as:

- **KeyGen**: Choose $K \xleftarrow{\$} \{0, 1\}^k$.
- **Tag**$(K, M)$: Output $t = F(K, M)$.
- **Verify**$(K, M, t)$: Output $1$ iff $F(K, M) = t$.

We prove that $\Pi$ is **strongly unforgeable** under chosen-message attack (SUF-CMA).

## Security Definitions

### PRF Advantage

Let $\text{PRF}\text{-}\text{adv}[A, F]$ denote the advantage of adversary $A$ in distinguishing $F(K, \cdot)$ from a truly random function $R: \mathcal{X} \to \mathcal{T}$, where $K \xleftarrow{\$} \{0, 1\}^k$:

$$\text{PRF}\text{-}\text{adv}[A, F] = \left| \Pr[A^{F(K,\cdot)} = 1] - \Pr[A^{R(\cdot)} = 1] \right|.$$

### MAC SUF-CMA Advantage

In the SUF-CMA game, the adversary $A$ proceeds as follows:

1. $A$ is given oracle access to $\text{Tag}(K, \cdot)$.
2. $A$ outputs a pair $(M^*, t^*)$.
3. $A$ **wins** if $\text{Verify}(K, M^*, t^*) = 1$ **and** $(M^*, t^*)$ has never been returned by the Tag oracle (i.e., either $M^*$ was never queried, or $M^*$ was queried but $t^*$ differs from the tag previously returned).

Let $\text{SUF}\text{-}\text{adv}[A, \Pi]$ denote the probability that $A$ wins this game.

## Theorem

For any SUF-CMA adversary $A$ making at most $q$ queries to the Tag oracle, there exists a PRF adversary $B$ such that:

$$\text{SUF}\text{-}\text{adv}[A, \Pi] \leq \text{PRF}\text{-}\text{adv}[B, F] + \frac{q + 1}{|\mathcal{T}|}.$$

### Interpretation

The adversary $A$ wins only if either:
- It distinguishes $F$ from a random function (captured by $\text{PRF}\text{-}\text{adv}[B, F]$), or
- It guesses a valid tag for an unqueried (or newly forged) message, which happens with probability at most $(q+1)/|\mathcal{T}|$ under a truly random function.

## Proof Sketch

We use a sequence of games and the hybrid argument.

### Game 0: The Real SUF-CMA Game

Game 0 is the actual SUF-CMA game for scheme $\Pi$ with PRF $F$. Here, the Tag oracle computes $F(K, M)$ using a uniformly random key $K \in \{0, 1\}^k$. Let $W_0$ be the event that $A$ wins in Game 0. Then:

$$\Pr[W_0] = \text{SUF}\text{-}\text{adv}[A, \Pi].$$

### Game 1: Replace $F$ with a Random Function $R$

Game 1 is identical to Game 0, except that the Tag oracle uses a truly random function $R: \mathcal{X} \to \mathcal{T}$ instead of $F(K, \cdot)$. Let $W_1$ be the event that $A$ wins in Game 1.

Consider the PRF adversary $B$ that uses $A$ as a subroutine:

1. $B$ receives oracle access to $\mathcal{O} \in \{F(K, \cdot), R(\cdot)\}$.
2. $B$ simulates the Tag oracle for $A$ by forwarding each query to $\mathcal{O}$ and returning the response.
3. When $A$ outputs $(M^*, t^*)$, $B$ outputs $1$ if $A$ won the game, and $0$ otherwise.

Then:
- When $\mathcal{O} = F(K, \cdot)$, the simulation is exactly Game 0, so $\Pr[B^{F(K,\cdot)} = 1] = \Pr[W_0]$.
- When $\mathcal{O} = R(\cdot)$, the simulation is exactly Game 1, so $\Pr[B^{R(\cdot)} = 1] = \Pr[W_1]$.

By definition of PRF advantage:

$$\left| \Pr[W_0] - \Pr[W_1] \right| = \text{PRF}\text{-}\text{adv}[B, F].$$

Hence:

$$\Pr[W_0] \leq \text{PRF}\text{-}\text{adv}[B, F] + \Pr[W_1].$$

### Game 2: Analyzing $\Pr[W_1]$ under a Random Function

In Game 1, the Tag oracle uses a truly random function $R$. We analyze the probability that $A$ wins.

Let $Q = \{M_1, \dots, M_q\}$ be the set of messages queried by $A$ to the Tag oracle, and let $t_i = R(M_i)$ for $i = 1, \dots, q$ be the tags returned.

$A$ wins if $R(M^*) = t^*$ and $(M^*, t^*) \notin \{(M_i, t_i) : i = 1, \dots, q\}$.

We bound $\Pr[W_1]$ by splitting into cases based on whether $M^* \in Q$:

**Case 1: $M^* \notin Q$.** Then $M^*$ was never queried, and $R(M^*)$ is uniformly distributed over $\mathcal{T}$ and independent of all previous oracle responses (since $R$ is a random function, and $M^*$ has not been queried). Thus:

$$\Pr[R(M^*) = t^* \mid M^* \notin Q] = \frac{1}{|\mathcal{T}|}.$$

**Case 2: $M^* \in Q$.** Then $M^* = M_i$ for some $i$, and the previously returned tag is $t_i = R(M_i)$. For $A$ to win, we need $t^* = R(M^*) = t_i$ **and** $t^* \neq t_i$, which is impossible. Wait — more precisely, the winning condition requires $(M^*, t^*)$ to be a *new* pair. If $M^* = M_i$, then $R(M^*) = t_i$, so the only valid tag for $M^*$ is $t_i$. But the adversary already knows $t_i$, so it cannot produce a *different* valid $t^*$. Hence, in this case, the probability of a successful forgery is exactly $0$.

Therefore:

$$\Pr[W_1] = \Pr[W_1 \mid M^* \notin Q] \cdot \Pr[M^* \notin Q] \leq \Pr[M^* \notin Q] \cdot \frac{1}{|\mathcal{T}|} \leq \frac{q + 1}{|\mathcal{T}|}.$$

More carefully: $A$ chooses $(M^*, t^*)$ after seeing $q$ responses. The adversary could try up to $q+1$ distinct messages (its $q$ queries plus one additional $M^*$). For each such message, the probability of guessing the correct tag under a random function is $1/|\mathcal{T}|$. By a union bound over at most $q+1$ attempts:

$$\Pr[W_1] \leq \frac{q + 1}{|\mathcal{T}|}.$$

### Putting It All Together

Combining the bounds:

$$\text{SUF}\text{-}\text{adv}[A, \Pi] = \Pr[W_0] \leq \text{PRF}\text{-}\text{adv}[B, F] + \frac{q + 1}{|\mathcal{T}|}.$$

This completes the proof. $\square$

## Remarks

- The term $\frac{q+1}{|\mathcal{T}|}$ is negligible when the tag space $\mathcal{T}$ is large (e.g., $|\mathcal{T}| = 2^{128}$), as is typical in practice.
- The proof shows that breaking the strong unforgeability of this MAC scheme is at least as hard as breaking the PRF security of $F$, up to a small guessing probability.
- The $q+1$ (rather than $q$) accounts for the forgery attempt on a message not in the query set, in addition to the $q$ queried messages.
