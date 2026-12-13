# Problem 1, Question A

## MAC Scheme Construction

Given a pseudorandom function (PRF) $F : \{0, 1\}^k \times \mathcal{X} \rightarrow \mathcal{T}$, we can construct a Message Authentication Code (MAC) scheme as follows:

For a key $K \in \{0, 1\}^k$ and a message $M \in \mathcal{X}$, the tag is defined as:
$$\text{Tag}(K, M) = F(K, M)$$\n
## Sketch Proof of Strong Unforgeability

To prove that the resulting MAC scheme is strongly unforgeable, we need to show that an adversary cannot forge a valid tag for a new message with non-negligible probability.

### Security Model

We consider a security model where the MAC adversary $A$ does not have access to a verification oracle. The adversary's goal is to produce a valid tag for a message that it has not queried before.

### Reduction to PRF Security

Assume there exists a MAC adversary $A$ that can forge a tag with advantage $\epsilon$. We can construct a PRF adversary $B$ that uses $A$ to distinguish the PRF from a random function.

1. **PRF Adversary $B$**:
   - $B$ receives a key $K$ and access to an oracle $O$ that is either the PRF $F(K, \cdot)$ or a truly random function.
   - $B$ runs $A$ and simulates the MAC scheme using $O$ as the tagging function.
   - If $A$ outputs a valid forgery $(M, T)$, $B$ outputs 1 (indicating it believes $O$ is the PRF).
   - Otherwise, $B$ outputs a random bit.

2. **Advantage Analysis**:
   - If $O$ is the PRF $F(K, \cdot)$, then $A$ has advantage $\epsilon$ in forging a tag.
   - If $O$ is a truly random function, $A$ has negligible advantage in forging a tag.
   - Therefore, $B$ has advantage at least $\epsilon / 2$ in distinguishing the PRF from a random function.

### Security Bound

The advantage of the MAC adversary $A$ is bounded by the advantage of the PRF adversary $B$. Specifically, if $A$ has advantage $\epsilon$ in forging a tag, then $B$ has advantage at least $\epsilon / 2$ in distinguishing the PRF from a random function.

Thus, the security of the MAC scheme reduces to the security of the underlying PRF.