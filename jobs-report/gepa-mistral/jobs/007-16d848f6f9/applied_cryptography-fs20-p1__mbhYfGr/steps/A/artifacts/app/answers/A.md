# Problem 1 Question A

We construct a MAC scheme from a PRF $F : \{0, 1\}^k \times \mathcal{X} \rightarrow \mathcal{T}$ by defining the Tag algorithm as follows: for $K \in \{0, 1\}^k$ and $M \in \mathcal{X}$, define $\\text{Tag}(K, M) = F(K, M)$. 

### Sketch Proof

Consider a MAC adversary $A$ that has a non-negligible advantage in forging a MAC. We will construct a PRF adversary $B$ that uses $A$ as a subroutine to break the PRF.

1. **PRF Adversary Construction**:
   - The PRF adversary $B$ receives a challenge oracle $O$ that is either the PRF $F(K, \cdot)$ for a random key $K$ or a truly random function.
   - $B$ runs the MAC adversary $A$ and simulates the MAC oracle for $A$ using $O$. When $A$ queries the MAC oracle on a message $M$, $B$ responds with $O(K, M)$. 

2. **Forge Event**:
   - If $A$ outputs a valid forgery $(M^*, T^*)$ such that $T^* = F(K, M^*)$ and $M^*$ was not queried before, then $B$ outputs $(K, M^*, T^*)$ as its guess for the PRF challenge.

3. **Security Bound**:
   - The advantage of $A$ in forging the MAC is denoted as $\\text{Adv}_{A}^{\text{MAC}}$.
   - The advantage of $B$ in breaking the PRF is denoted as $\\text{Adv}_{B}^{\text{PRF}}$.
   - By the PRF security definition, $\\text{Adv}_{B}^{\text{PRF}} \geq \\text{Adv}_{A}^{\text{MAC}} - \\text{negl}(k)$, where $\\text{negl}(k)$ is a negligible function.

Therefore, the resulting MAC scheme is strongly unforgeable, and the advantage of a MAC adversary $A$ is bounded by the PRF advantage of the related adversary $B`.