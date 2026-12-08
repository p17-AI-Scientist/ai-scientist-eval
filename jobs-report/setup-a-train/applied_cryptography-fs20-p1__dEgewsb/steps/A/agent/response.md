

## Problem 1A: Sketch Proof of Security for PRF-based MAC

**1. Security Definitions**

Let $F: \{0,1\}^k \times \mathcal{X} \rightarrow \mathcal{T}$ be a pseudorandom function (PRF). The MAC scheme is defined by $\text{Tag}(K, M) = F(K, M)$.

*PRF Advantage:* An adversary $B$ interacts with an oracle $\mathcal{O}$ which is either $F(K, \cdot)$ for a uniformly chosen $K \in \{0,1\}^k$ or a truly random function $R: \mathcal{X} \rightarrow \mathcal{T}$. The distinguishing advantage of $B$ is defined as:
$$\text{Adv}_{\text{PRF}}(B) = \left| \Pr[B^{F(K,\cdot)}(1^\lambda) = 1] - \Pr[B^{R(\cdot)}(1^\lambda) = 1] \right|$$

*MAC Strong Unforgeability Advantage (SUF-CMA without verification oracle):* An adversary $A$ is given access to a signing oracle $\text{Tag}(K, \cdot)$. $A$ outputs a candidate forgery $(M^*, T^*)$. $A$ wins if $T^* = \text{Tag}(K, M^*)$ and either:
(i) $M^*$ was never queried to the signing oracle, or 
(ii) $M^*$ was queried but $T^*$ differs from the tag returned for $M^*$.
The advantage of $A$ is:
$$\text{Adv}_{\text{MAC}}(A) = \Pr[A \text{ wins}]$$

**2. Reduction**

We construct a PRF adversary $B$ that uses $A$ to distinguish between $F$ and $R$.

$B$ operates as follows:
1. $B$ receives oracle access to $\mathcal{O}$.
2. $B$ runs $A$ as a subroutine.
3. Whenever $A$ queries the signing oracle on a message $M_i$, $B$ queries its own oracle $\mathcal{O}(M_i)$ and returns the response to $A$.
4. When $A$ outputs a pair $(M^*, T^*)$, $B$ simulates the verification condition locally. Specifically, $B$ queries $\mathcal{O}(M^*)$ to check if $(M^*, T^*)$ constitutes a valid strong forgery according to the rules above.
   - If $(M^*, T^*)$ is a valid strong forgery, $B$ outputs $1$.
   - Otherwise, $B$ outputs $0$.

**3. Security Analysis**

We analyze the probability of $B$ outputting $1$ in the real and ideal worlds:

*Real World ($\mathcal{O} = F(K, \cdot)$):* 
The view provided to $A$ by $B$ is perfectly identical to the real MAC security game, as $B$ simply forwards queries and responses from the real PRF. Thus, the probability that $A$ successfully forges a tag is exactly the MAC advantage:
$$\Pr[B^{F(K,\cdot)} = 1] = \text{Adv}_{\text{MAC}}(A)$$

*Ideal World ($\mathcal{O} = R(\cdot)$):* 
Here, $R$ is a truly random function. We consider the two ways $A$ can win a strong forgery:
- **Case 1: $M^*$ was not queried.** The value $R(M^*)$ is uniformly distributed in $\mathcal{T}$ and independent of all other values seen by $A$. Since $A$ must guess $T^* = R(M^*)$, the probability of success is exactly $1/|\mathcal{T}|$.
- **Case 2: $M^*$ was queried.** The value $R(M^*)$ is already fixed to the tag returned during the query phase. For $A$ to win, it must output a *different* tag $T^* \neq \text{Tag}(K, M^*)$ such that $T^* = R(M^*)$. Since $R(M^*)$ is already known and fixed, the probability of guessing a different valid tag is $0$.

Combining these, the total probability that $A$ wins in the ideal world is bounded by the probability of Case 1:
$$\Pr[B^{R(\cdot)} = 1] \le \frac{1}{|\mathcal{T}|}$$

**4. Concrete Security Bound**

By the definition of PRF advantage:
$$\text{Adv}_{\text{PRF}}(B) = \left| \Pr[B^{F} = 1] - \Pr[B^{R} = 1] \right| \ge \text{Adv}_{\text{MAC}}(A) - \frac{1}{|\mathcal{T}|}$$

Rearranging the inequality yields the final concrete security bound:
$$\text{Adv}_{\text{MAC}}(A) \le \text{Adv}_{\text{PRF}}(B) + \frac{1}{|\mathcal{T}|}$$

This bound demonstrates that the scheme is strongly unforgeable as long as the underlying PRF is secure (i.e., $\text{Adv}_{\text{PRF}}(B)$ is negligible) and the tag space $\mathcal{T}$ is sufficiently large (e.g., $|\mathcal{T}| \ge 2^{128}$).