# Problem 1A — Proof of Strong Unforgeability for PRF-Based MAC

## Construction

Let $F: \{0,1\}^k \times \mathcal{X} \to \mathcal{T}$ be a secure pseudorandom function (PRF). The MAC scheme $\Pi = (\text{KeyGen}, \text{Tag}, \text{Verify})$ is defined as:

- $\text{KeyGen}(1^\lambda) \to K \xleftarrow{\$} \{0,1\}^k$.
- $\text{Tag}(K, M) = F(K, M)$ for $M \in \mathcal{X}$.
- $\text{Verify}(K, M, T) = \text{accept} \iff T = F(K, M)$.

We prove that $\Pi$ is **strongly unforgeable under chosen-message attacks** (SUF-CMA) in the model where the adversary does not have access to a verification oracle.

## Security Definitions

**PRF Advantage.** For any adversary $B$, let $\text{Adv}^{\text{prf}}_F(B) = \left| \Pr[B^{F(K,\cdot)} = 1] - \Pr[B^{R(\cdot)} = 1] \right|$, where $K \xleftarrow{\$} \{0,1\}^k$ and $R: \mathcal{X} \to \mathcal{T}$ is chosen uniformly at random from the set of all functions.

**MAC Advantage (SUF-CMA, no verification oracle).** For any adversary $A$, let $\text{Adv}^{\text{suft}}_{\Pi}(A) = \Pr\big[A^{\text{Tag}(\cdot)} \text{ outputs } (M^*, T^*) \mid M^* \notin \{M_1, \dots, M_q\} \text{ or } T^* \neq \text{Tag}(K, M^*)\big]$, where the probability is over the key and the adversary's randomness, and $M_1, \dots, M_q$ are the queries made by $A$.

## Theorem

For any SUF-CMA adversary $A$ that makes $q$ Tag queries, there exists an adversary $B$ such that

$$
\text{Adv}^{\text{suft}}_{\Pi}(A) \;\le\; \text{Adv}^{\text{prf}}_F(B) \;+\; \frac{1}{|\mathcal{T}|}.
$$

Here $|\mathcal{T}|$ is the size of the tag space.

## Proof

The proof proceeds by a sequence of games and a reduction from the MAC unforgeability game to the PRF distinguishing game.

### Game 0: The real SUF-CMA game

This is the standard SUF-CMA game. The challenger chooses $K \xleftarrow{\$} \{0,1\}^k$, gives $A$ access to a $\text{Tag}(\cdot) = F(K, \cdot)$ oracle, and $A$ outputs $(M^*, T^*)$. $A$ wins if $T^* = F(K, M^*)$ and either $M^*$ was never queried or $T^*$ is a new tag for $M^*$ (in this construction, since the tag is deterministic, any valid tag equals $F(K, M^*)$, so the adversary wins precisely when $T^* = F(K, M^*)$ and $(M^*, T^*)$ was not previously returned by the oracle).

Let $p_0 = \Pr[A \text{ wins in Game 0}] = \text{Adv}^{\text{suft}}_{\Pi}(A)$.

### Game 1: Replace the PRF with a truly random function

In this game, the challenger's oracle is no longer $F(K, \cdot)$ but a random function $R: \mathcal{X} \to \mathcal{T}$. The adversary $A$ still outputs $(M^*, T^*)$ and wins if $T^* = R(M^*)$ and $(M^*, T^*)$ was not previously returned.

By definition of a PRF, any adversary $B$ that distinguishes Game 0 from Game 1 can be used to build a PRF distinguisher. Specifically, construct $B$ as follows: $B$ has access to an oracle $\mathcal{O}$ (which is either $F(K, \cdot)$ or a random function $R(\cdot)$) and simulates the MAC game for $A$ by forwarding $\mathcal{O}$ as $A$'s Tag oracle, then outputs whatever $A$ outputs. This gives

$$
\left| \Pr[A \text{ wins in Game 0}] - \Pr[A \text{ wins in Game 1}] \right| \;\le\; \text{Adv}^{\text{prf}}_F(B),
$$

where $B$ makes the same $q$ queries to its oracle as $A$ makes to the Tag oracle.

### Game 2: Analyze Game 1 (random function)

In Game 1, the oracle is a truly random function $R$. We claim that $A$'s probability of winning in Game 1 is at most $1/|\mathcal{T}|$.

Let $S = \{(M_1, R(M_1)), \dots, (M_q, R(M_q))\}$ be the set of tag-value pairs returned to $A$ during its queries. $A$ wins if it outputs $(M^*, T^*)$ such that $T^* = R(M^*)$ and $(M^*, T^*) \notin S$. We consider two cases:

1. **$M^*$ was not queried by $A$.** Then $R(M^*)$ has not yet been revealed to $A$. Since $R$ is a random function, $R(M^*)$ is uniform and independent of everything $A$ has seen, drawn from $\mathcal{T}$. The probability that $A$'s guess $T^*$ equals $R(M^*)$ is exactly $1/|\mathcal{T}|$.

2. **$M^*$ was queried by $A$, but $T^*$ differs from the tag returned.** In this construction, $\text{Tag}(K, M^*) = F(K, M^*)$ is deterministic, so there is exactly one valid tag for $M^*$. If $T^*$ was not previously returned, then $T^* \neq R(M^*)$ (since $R(M^*)$ is the unique tag returned for that query). Hence $A$ cannot win in this case.

Therefore, the only way $A$ can win in Game 1 is via case (1), and

$$
\Pr[A \text{ wins in Game 1}] \;\le\; \frac{1}{|\mathcal{T}|}.
$$

### Putting it together

By the triangle inequality:

$$
\begin{aligned}
\text{Adv}^{\text{suft}}_{\Pi}(A) &= \Pr[A \text{ wins in Game 0}] \\
&\le \Pr[A \text{ wins in Game 1}] + \left| \Pr[A \text{ wins in Game 0}] - \Pr[A \text{ wins in Game 1}] \right| \\
&\le \frac{1}{|\mathcal{T}|} + \text{Adv}^{\text{prf}}_F(B).
\end{aligned}
$$

This completes the proof. $\hfill\square$

## Remarks

- The reduction is tight: the adversary $B$ simply runs $A$ and forwards its oracle to $A$, incurring no additional computational cost beyond $A$'s own work.
- The term $1/|\mathcal{T}|$ is the "guessing" probability — the chance that a random guess for the tag is correct. For a well-chosen tag length (e.g., 128 bits), this term is negligible.
- This scheme is **not** a nonce-based MAC in the standard sense because it lacks nonce handling; the construction is the basic PRF-based MAC, which is SUF-CMA secure as long as no message is signed twice with the same key (which is trivially the case for deterministic MACs).
