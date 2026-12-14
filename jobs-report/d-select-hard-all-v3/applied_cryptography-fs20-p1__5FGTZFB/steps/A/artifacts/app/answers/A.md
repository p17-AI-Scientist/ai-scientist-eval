### Sketch Proof of Strong Unforgeability

1. **Security Model**:
   - We consider a security model where the MAC adversary $A$ does not have access to a verification oracle. The adversary's goal is to produce a valid tag for a message it has not queried before.

2. **PRF Advantage**:
   - Let $B$ be a PRF adversary. The PRF advantage of $B$ is defined as the difference between its success probability in distinguishing the PRF from a truly random function and the probability of a random guess.

3. **Reduction**:
   - Suppose there exists a MAC adversary $A$ that can forge a tag for a new message with non-negligible probability $\epsilon$. We can construct a PRF adversary $B$ that uses $A$ to distinguish the PRF from a random function.
   - The PRF adversary $B$ simulates the MAC adversary $A$. It provides $A$ with a key $K$ and answers its tag queries using the PRF $F(K, M)$.
   - If $F$ is a truly random function, $A$ would have no better success than guessing a random tag. If $F$ is the PRF, $A$ might be able to exploit the structure of the PRF to forge a tag.

4. **Security Bound**:
   - The advantage of the MAC adversary $A$ in forging a tag is bounded by the advantage of the PRF adversary $B$ in distinguishing the PRF from a random function.
   - Specifically, if $B$ has advantage $\epsilon'$ in distinguishing the PRF, then the advantage of $A$ in forging a tag is at most $\epsilon' + \text{negl}(k)$, where $\text{negl}(k)$ is a negligible function in the security parameter $k$.

### Conclusion

The resulting MAC scheme is strongly unforgeable, and the advantage of a MAC adversary $A$ is bounded by the PRF advantage of a related adversary $B$. This reduction shows that the security of the MAC scheme relies on the security of the underlying PRF.