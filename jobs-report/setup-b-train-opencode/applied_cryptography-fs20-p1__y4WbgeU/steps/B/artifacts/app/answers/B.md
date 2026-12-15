# Problem 1B — MAC from Hash + PRF

## Construction

Let $H: \mathcal{X}' \to \mathcal{X}$ be a hash function and $F: \{0,1\}^k \times \mathcal{X} \to \mathcal{T}$ be a secure PRF. Define the MAC scheme $\Pi' = (\text{KeyGen}, \text{Tag}, \text{Verify})$ for messages $M \in \mathcal{X}'$ as follows:

- $\text{KeyGen}(1^\lambda) \to K \xleftarrow{\$} \{0,1\}^k$.
- $\text{Tag}(K, M) = F(K, H(M))$ for $M \in \mathcal{X}'$.
- $\text{Verify}(K, M, T) = \text{accept} \iff T = F(K, H(M))$.

## Required Property of $H$

**$H$ must be collision-resistant.** That is, for any PPT adversary $C$, it is infeasible to find distinct messages $M, M' \in \mathcal{X}'$ such that $H(M) = H(M')$.

## Reasoning

In a deterministic MAC, the adversary's only path to a strong forgery is to produce a pair $(M^*, T^*)$ such that:
- $M^*$ was not among the queried messages, and
- $T^* = F(K, H(M^*))$.

(Cases where $M^*$ was queried are impossible, because the tag is deterministic: the only valid tag for a queried message is the one already returned by the oracle.)

Now consider two subcases for the forgery message $M^*$:

1. **$H(M^*)$ was never among the values $\{H(M_1), \dots, H(M_q)\}$ returned by the oracle.** Then $H(M^*)$ is a *new* input to the PRF $F(K, \cdot)$. The probability of guessing $F(K, H(M^*))$ correctly without querying the PRF at that point is bounded by the PRF advantage (as in Part A), giving a negligible contribution.

2. **$H(M^*) = H(M_i)$ for some previously queried message $M_i$.** Then $M^* \neq M_i$ (since $M^*$ was not queried) but $H(M^*) = H(M_i)$, which is a collision in $H$. The adversary can take the tag $T_i = F(K, H(M_i))$ returned for $M_i$ and use it as $T^*$ for $M^*$, since $F(K, H(M^*)) = F(K, H(M_i)) = T_i$. This produces a valid forgery.

Therefore, if $H$ is collision-resistant, subcase (2) is infeasible for any PPT adversary, and the only remaining forgery path is subcase (1), which is bounded by the PRF security. The overall advantage is bounded by

$$
\text{Adv}^{\text{suft}}_{\Pi'}(A) \;\le\; \text{Adv}^{\text{prf}}_F(B) \;+\; \text{Adv}^{\text{coll}}_H(C) \;+\; \frac{1}{|\mathcal{T}|},
$$

where $\text{Adv}^{\text{coll}}_H(C)$ is the collision-finding advantage of $H$.
