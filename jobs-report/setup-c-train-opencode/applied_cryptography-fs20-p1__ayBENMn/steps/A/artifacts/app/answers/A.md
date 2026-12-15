# Problem 1, Question A

To prove that the MAC scheme constructed from a PRF $F : \{0, 1\}^k \times \mathcal{X} \rightarrow \mathcal{T}$ is strongly unforgeable, we follow these steps:

1. **Define the MAC Scheme:**
   - The MAC scheme is defined as $\\text{Tag}(K, M) = F(K, M)$, where $K$ is the key and $M$ is the message.

2. **Security Model:**
   - We consider a security model where the MAC adversary $A$ does not have access to a verification oracle. The adversary's goal is to produce a valid tag for a new message that it has not queried before.

3. **PRF Advantage:**
   - The PRF advantage of an adversary $B$ is defined as the difference between its success probability in distinguishing the PRF from a random function and its success probability in distinguishing a random function from another random function.

4. **Reduction:**
   - We need to show that if there exists an adversary $A$ that can forge a MAC with non-negligible probability, then we can construct an adversary $B$ that can distinguish the PRF from a random function with a related non-negligible probability.

5. **Constructing Adversary $B$:**
   - Adversary $B$ is given oracle access to a function $f$ that is either the PRF $F(K, \\cdot)$ for a random key $K$ or a truly random function.
   - $B$ simulates the MAC adversary $A$ by providing $f$ as the tagging oracle to $A$.
   - If $A$ outputs a valid forgery $(M, T)$, $B$ checks if $f(M) = T$. If so, $B$ outputs 1 (indicating it believes $f$ is the PRF); otherwise, it outputs 0.

6. **Security Bound:**
   - The advantage of $A$ in forging the MAC is $\\text{Adv}_{A}^{\\text{MAC}} = \\Pr[A \\text{ forges}]$.
   - The advantage of $B$ in distinguishing the PRF from a random function is $\\text{Adv}_{B}^{\\text{PRF}} = |\\Pr[B^{F(K, \\cdot)} = 1] - \\Pr[B^{f} = 1]|$, where $f$ is a random function.
   - The security bound is given by $\\text{Adv}_{A}^{\\text{MAC}} \\leq \\text{Adv}_{B}^{\\text{PRF}} + \\text{negl}(k)$, where $\\text{negl}(k)$ is a negligible function in the security parameter $k$.

7. **Conclusion:**
   - The resulting MAC scheme is strongly unforgeable because the advantage of any MAC adversary $A$ is bounded by the advantage of a related PRF adversary $B$ plus a negligible function.
