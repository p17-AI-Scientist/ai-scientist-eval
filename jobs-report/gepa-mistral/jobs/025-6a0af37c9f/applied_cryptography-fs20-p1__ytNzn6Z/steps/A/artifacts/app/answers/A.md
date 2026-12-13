# Problem 1, Question A: PRF-based MAC Scheme Proof

We aim to prove that the MAC scheme constructed from a PRF $F : \{0, 1\}^k \times \mathcal{X} \rightarrow \mathcal{T}$ is strongly unforgeable.

## Definitions

1. **PRF Security**: A function $F$ is a PRF if no efficient adversary can distinguish it from a truly random function. Formally, for any adversary $B$, the PRF advantage is:
   $$\n   \text{Adv}_{F}^{\text{prf}}(B) = |Pr[B^{F(K, \cdot)} = 1] - Pr[B^{R(\cdot)} = 1]|\n   $$\n   where $K$ is uniformly random in \{0, 1\}^k and $R$ is a truly random function.

2. **Strongly Unforgeable MAC**: A MAC scheme is strongly unforgeable if no efficient adversary can produce a valid tag for a new message, even after seeing tags for other messages. Formally, for any adversary $A$, the MAC forgery advantage is:
   $$\n   \text{Adv}_{F}^{\text{mac}}(A) = Pr[A^{\text{Tag}(K, \cdot)}(M, T) = 1]\n   $$\n   where $(M, T)$ is a new message-tag pair not output by \text{Tag}(K, \cdot).

## Proof

Consider a MAC adversary $A$ with advantage $\epsilon$ against the scheme $\text{Tag}(K, M) = F(K, M)$. We construct a PRF adversary $B$ that uses $A$ as a subroutine.

1. $B$ receives oracle access to a function $O$ (which is either $F(K, \cdot)$ or a random function $R$).
2. $B$ runs $A$ and simulates the \text{Tag} oracle for $A$ using $O$.
3. When $A$ outputs a forgery $(M^*, T^*)$, $B$ checks if $O(K, M^*) = T^*$.
4. If they match, $B$ outputs 1 (indicating it thinks $O$ is $F(K, \cdot)$); otherwise, it outputs 0.

The advantage of $B$ is:
$$\n\text{Adv}_{F}^{\text{prf}}(B) \geq \frac{1}{q} \cdot \text{Adv}_{F}^{\text{mac}}(A) - \frac{1}{|\mathcal{T}|}\n$$\nwhere $q$ is the number of queries $A$ makes to its \text{Tag} oracle, and $|\mathcal{T}|$ is the size of the tag space.

## Security Bound

From the above, we get the following security bound:
$$\n\text{Adv}_{F}^{\text{mac}}(A) \leq q \cdot \text{Adv}_{F}^{\text{prf}}(B) + q \cdot \frac{1}{|\mathcal{T}|}\n$$\n
This shows that if $F$ is a secure PRF, then the MAC scheme \text{Tag}(K, M) = F(K, M) is strongly unforgeable. The security of the MAC scheme reduces to the security of the underlying PRF, with an additional term accounting for the probability of guessing a valid tag uniformly at random.
