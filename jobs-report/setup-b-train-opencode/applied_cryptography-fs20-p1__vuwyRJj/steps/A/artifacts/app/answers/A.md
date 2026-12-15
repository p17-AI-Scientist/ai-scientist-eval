# Problem 1A: Strong Unforgeability of PRF-based MAC

To prove that the MAC scheme constructed from a PRF $F : \{0, 1\}^k \times \mathcal{X} \rightarrow \mathcal{T}$ is strongly unforgeable, we use a reductionist security proof. The idea is to show that if there exists an adversary $A$ that can forge a MAC tag with non-negligible probability, then we can construct a PRF adversary $B$ that can distinguish the PRF from a random function with a related non-negligible probability.

## Security Definition

A MAC scheme is strongly unforgeable if no probabilistic polynomial-time (PPT) adversary $A$ can produce a valid tag for a new message with non-negligible probability, even after seeing tags for other messages. Formally, for a MAC scheme $(\text{Tag}, \text{Verify})$, we define the advantage of $A$ as:

$$\n\text{Adv}_{A}^{\text{MAC}} = \Pr\left[ K \xleftarrow{\$} \{0, 1\}^k; (M, T) \xleftarrow{\$} A^{\text{Tag}(K, \cdot)} : \text{Verify}(K, M, T) = 1 \land M \notin \mathcal{Q} \right]\n$$

where $\mathcal{Q}$ is the set of messages queried by $A$.

## Reductionist Proof

We construct a PRF adversary $B$ that uses $A$ as a subroutine. The adversary $B$ is given oracle access to a function $f$ and needs to determine whether $f$ is the PRF $F(K, \cdot)$ for a random key $K$ or a truly random function.

1. **Setup**: $B$ receives a challenge oracle $f$ and needs to determine if it is $F(K, \cdot)$ or a random function.
2. **Simulate the MAC Adversary**: $B$ runs $A$ and simulates the Tag oracle for $A$ using the challenge oracle $f$. That is, when $A$ queries the Tag oracle on a message $M$, $B$ responds with $f(M)$.
3. **Output**: When $A$ outputs a forgery $(M, T)$, $B$ checks if $T = f(M)$. If so, $B$ outputs 1 (indicating that $f$ is the PRF); otherwise, it outputs 0 (indicating that $f$ is a random function).

## Security Bound

The advantage of $B$ in distinguishing the PRF from a random function is related to the advantage of $A$ in forging a MAC tag. Specifically, if $A$ has a non-negligible advantage $\epsilon$ in forging a MAC tag, then $B$ has an advantage of at least $\epsilon/2$ in distinguishing the PRF from a random function.

Formally, the security bound can be stated as:

$$\n\text{Adv}_{B}^{\text{PRF}} \geq \frac{1}{2} \text{Adv}_{A}^{\text{MAC}} - \text{negl}(k)\n$$

where $\text{negl}(k)$ is a negligible function in the security parameter $k$.

## Conclusion

Since the PRF $F$ is assumed to be secure, the advantage $\text{Adv}_{B}^{\text{PRF}}$ is negligible. Therefore, the advantage $\text{Adv}_{A}^{\text{MAC}}$ must also be negligible, proving that the MAC scheme is strongly unforgeable.

### Answer to Problem 1A

To summarize, the MAC scheme constructed from a PRF $F$ is strongly unforgeable. The security reduction shows that if there exists a MAC adversary $A$ with non-negligible advantage, then there exists a PRF adversary $B$ with related non-negligible advantage. Since the PRF is secure, the MAC scheme inherits this security, ensuring that it is strongly unforgeable.