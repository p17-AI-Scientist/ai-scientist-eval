# Problem 1, Question A

To prove that the MAC scheme constructed from a PRF $F : \{0, 1\}^k \times \mathcal{X} \rightarrow \mathcal{T}$ is strongly unforgeable, we need to show that an adversary cannot forge a valid tag for a new message with non-negligible probability.

## Security Definition

A MAC scheme is strongly unforgeable if no probabilistic polynomial-time (PPT) adversary $A$ can produce a valid tag for a message that it has not previously queried, even when given access to a tagging oracle.

## Construction

Given a PRF $F$, the MAC scheme is defined as follows:
- **Tag Algorithm**: For a key $K \in \{0, 1\}^k$ and a message $M \in \mathcal{X}$, the tag is computed as $\\text{Tag}(K, M) = F(K, M)$.

## Proof Sketch

1. **PRF Security**: Assume that $F$ is a secure PRF. This means that an adversary $B$ cannot distinguish $F(K, \\cdot)$ from a truly random function with non-negligible advantage.

2. **Adversary $A$**: Consider an adversary $A$ that tries to forge a valid tag for a new message. The adversary $A$ can make multiple queries to the tagging oracle, but it cannot query the same message more than once.

3. **Reduction to PRF Security**: We construct an adversary $B$ that uses $A$ to break the PRF security of $F$. The adversary $B$ is given oracle access to a function $O$ that is either $F(K, \\cdot)$ for a random key $K$ or a truly random function.

4. **Simulation**: The adversary $B$ simulates the tagging oracle for $A$ using $O$. When $A$ queries a message $M$, $B$ responds with $O(M)$.

5. **Forgery Attempt**: If $A$ outputs a valid forgery $(M^*, T^*)$, then $B$ checks if $T^* = O(M^*)$. If so, $B$ outputs 1 (indicating that $O$ is $F(K, \\cdot)$); otherwise, it outputs 0.

6. **Advantage Analysis**: The advantage of $A$ in forging a valid tag is related to the advantage of $B$ in distinguishing $F(K, \\cdot)$ from a random function. Specifically, if $A$ has a non-negligible advantage in forging, then $B$ also has a non-negligible advantage in breaking the PRF security.

## Concrete Security Bound

Let $\\text{Adv}_{F, B}^{\\text{prf}}$ denote the advantage of adversary $B$ in breaking the PRF security of $F$. Then, the advantage of adversary $A$ in forging a valid tag is bounded by:
$$\\n\\text{Adv}_{F, A}^{\\text{mac}} \\leq \\text{Adv}_{F, B}^{\\text{prf}} + \\epsilon$$
where $\\epsilon$ is a negligible function.

## Conclusion

Since $F$ is a secure PRF, the MAC scheme constructed from $F$ is strongly unforgeable. The security of the MAC scheme reduces to the security of the underlying PRF.
