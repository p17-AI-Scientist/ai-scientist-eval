# Problem 1B: Hashed MAC Construction

## Construction

Given a hash function $H: \mathcal{X}' \to \mathcal{X}$ and a PRF $F: \{0, 1\}^k \times \mathcal{X} \to \mathcal{T}$, we define the MAC scheme $\Pi' = (\text{KeyGen}', \text{Tag}', \text{Verify}')$ for messages in $\mathcal{X}'$ as follows:

- **KeyGen'**: Choose $K \xleftarrow{\$} \{0, 1\}^k$. (Same key space as the underlying PRF.)
- **Tag'$(K, M)$**: Compute $m = H(M)$ for $M \in \mathcal{X}'$, then output $t = F(K, m)$.
- **Verify'$(K, M, t)$**: Output $1$ iff $F(K, H(M)) = t$.

## Required Property of $H$

The hash function $H$ must be **collision resistant**.

## Reasoning

Suppose $H$ is collision resistant and the underlying PRF $F$ is secure. We argue that the constructed MAC $\Pi'$ is strongly unforgeable by analyzing how a forger $A$ can succeed against $\Pi'$.

Let $Q = \{M_1, \dots, M_q\}$ be the set of messages queried by $A$ to the Tag oracle, with corresponding tags $t_i = \text{Tag}(K, M_i) = F(K, H(M_i))$. When $A$ outputs a forgery $(M^*, t^*)$, we consider two exhaustive cases:

**Case 1: A collision in $H$ occurs.**
There exists some $M_i \in Q$ such that $H(M^*) = H(M_i)$ with $M^* \neq M_i$. Then:
$$\text{Verify}'(K, M^*, t) = 1 \iff F(K, H(M^*)) = F(K, H(M_i)) \iff t = t_i.$$
Thus, $A$ can simply query $\text{Tag}(K, M_i)$ to obtain $t_i = F(K, H(M_i))$ and then output $(M^*, t_i)$ as a forgery — it is valid because $H(M^*) = H(M_i)$, and it is new because $M^*$ was never queried. This gives $A$ a free forgery whenever a collision in $H$ is found.

If $H$ is collision resistant, the probability of finding such a collision is negligible.

**Case 2: No collision in $H$ occurs.**
$H(M^*) \neq H(M_i)$ for all $i = 1, \dots, q$. Then $H(M^*)$ is a fresh, previously unqueried input to the PRF $F$. By the PRF security of $F$ (using the same game-hopping argument as in part (a)), we can replace $F(K, \cdot)$ with a truly random function $R: \mathcal{X} \to \mathcal{T}$. Under a random function, $R(H(M^*))$ is uniformly distributed over $\mathcal{T}$, independent of the adversary's view (since $H(M^*)$ was never queried). Therefore:
$$\Pr[t^* = R(H(M^*))] = \frac{1}{|\mathcal{T}|}.$$
By a union bound over the at most $q + 1$ points (the $q$ queried inputs plus $H(M^*)$), the probability of a successful forgery is at most $(q + 1)/|\mathcal{T}|$.

## Security Bound

Combining both cases, for any adversary $A$ against $\Pi'$, there exist adversaries $C$ and $B$ such that:

$$\text{SUF}\text{-}\text{adv}[A, \Pi'] \leq \text{Coll}\text{-}\text{adv}[C, H] + \text{PRF}\text{-}\text{adv}[B, F] + \frac{q + 1}{|\mathcal{T}|},$$

where:
- $\text{Coll}\text{-}\text{adv}[C, H]$ is the collision-finding advantage of $C$ against $H$. Adversary $C$ runs $A$, answers all Tag queries directly, and outputs $(M^*, M_j)$ as a collision whenever $A$ produces a forgery in Case 1 (with $M_j \in Q$ such that $H(M^*) = H(M_j)$).
- $\text{PRF}\text{-}\text{adv}[B, F]$ is the standard PRF distinguishing advantage (same reduction as in part (a)).
- $\frac{q + 1}{|\mathcal{T}|}$ is the random-tag guessing bound from Case 2.

Since each term is negligible under the stated assumptions, the MAC $\Pi'$ is strongly unforgeable under chosen-message attack.

## Summary

- **Construction**: $\text{Tag}(K, M) = F(K, H(M))$.
- **Required property**: $H$ must be **collision resistant**. Without it, an adversary finds $M \neq M'$ with $H(M) = H(M')$, queries $M$ to get $t = F(K, H(M))$, and forges $(M', t)$ as a valid MAC for a never-before-queried message.
