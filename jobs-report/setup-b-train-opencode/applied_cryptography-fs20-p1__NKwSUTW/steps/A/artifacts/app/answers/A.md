# Problem 1 (25 points)

## Problem context

This question is about PRFs and nonce-based MAC algorithms.

## Question A (6 points)

One can construct a MAC scheme from a PRF $F : \{0, 1\}^k \times \mathcal{X} \rightarrow \mathcal{T}$ by defining the Tag algorithm as follows: for $K \in \{0, 1\}^k$ and $M \in \mathcal{X}$, define $\\text{Tag}(K, M) = F(K, M)$. Give a sketch proof that the resulting scheme is strongly unforgeable, stating a concrete security bound on the advantage of a MAC adversary $A$ in terms of the PRF advantage of a related adversary $B$. (You may use a security model in which the MAC adversary does not have access to a verification oracle.)

### Sketch Proof

1. **Assumption**: The PRF $F$ is secure. This means that any efficient adversary $B$ has a negligible advantage in distinguishing $F(K, \cdot)$ from a truly random function, where $K$ is chosen uniformly at random from $\\{0, 1\\}^k$.

2. **MAC Scheme Definition**: The MAC scheme is defined as $\\text{Tag}(K, M) = F(K, M)$. The verification algorithm checks if the tag $T$ matches $F(K, M)$ for a given message $M$.

3. **Security Goal**: We want to show that the MAC scheme is strongly unforgeable. This means that an adversary $A$ cannot produce a valid tag for any message $M$ that it has not seen before, even if it has access to the tags of other messages.

4. **Reduction**: Suppose there exists an adversary $A$ that can forge a valid tag for a message $M$ with non-negligible probability $\\epsilon$. We will construct an adversary $B$ that uses $A$ to distinguish $F(K, \cdot)$ from a random function with non-negligible advantage.

5. **Adversary $B$**: 
   - **Input**: $B$ receives oracle access to a function $O : \mathcal{X} \rightarrow \mathcal{T}$. This function is either $F(K, \cdot)$ for a random key $K$, or a truly random function.
   - **Simulation**: $B$ simulates the MAC scheme for $A$ using the oracle $O$. When $A$ requests a tag for a message $M$, $B$ queries $O$ on $M$ and returns the result to $A$.
   - **Forgery**: If $A$ outputs a valid tag $T$ for a message $M$ that it has not seen before, $B$ checks if $T = O(M)$. If so, $B$ outputs 1 (indicating that $O$ is $F(K, \cdot)$); otherwise, it outputs 0 (indicating that $O$ is a random function).

6. **Analysis**: 
   - If $O$ is $F(K, \cdot)$, then $A$ has advantage $\\epsilon$ in forging a valid tag, so $B$ outputs 1 with probability $\\epsilon/2 + 1/2$.
   - If $O$ is a random function, then $A$ has negligible advantage in forging a valid tag, so $B$ outputs 1 with probability $1/2$.
   - Therefore, $B$ has advantage $\\epsilon/2$ in distinguishing $F(K, \cdot)$ from a random function.

7. **Security Bound**: The advantage of $A$ in forging a valid tag is at most the advantage of $B$ in distinguishing $F(K, \cdot)$ from a random function. If $F$ is a secure PRF, then the advantage of $B$ is negligible, and thus the advantage of $A$ is also negligible.

### Conclusion

The MAC scheme constructed from a PRF $F$ is strongly unforgeable. The security of the MAC scheme reduces to the security of the underlying PRF. Specifically, if an adversary $A$ can forge a valid tag with probability $\\epsilon$, then there exists an adversary $B$ that can distinguish $F(K, \cdot)$ from a random function with advantage $\\epsilon/2$. Therefore, the advantage of $A$ is bounded by the PRF advantage of $B$.