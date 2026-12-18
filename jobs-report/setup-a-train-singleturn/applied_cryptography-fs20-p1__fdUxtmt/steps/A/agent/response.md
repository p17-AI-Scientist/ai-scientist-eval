

### Sketch Proof

Let $\Pi = (\text{KeyGen}, \text{Tag}, \text{Verify})$ be the MAC scheme defined in the problem, where:
- $\text{KeyGen}(1^k)$ outputs $K \leftarrow \{0, 1\}^k$.
- $\text{Tag}(K, M) = F(K, M)$.
- $\text{Verify}(K, M, \tau) = 1 \iff \tau = F(K, M)$.

Since $\Pi$ is deterministic, **strong unforgeability under chosen-message attack (SUF-CMA)** is equivalent to standard unforgeability. An adversary $A$ wins the SUF-CMA game if it outputs a pair $(M^*, \tau^*)$ such that $\text{Verify}(K, M^*, \tau^*) = 1$ and $M^*$ was not previously queried to the Tag oracle. (Because the scheme is deterministic, $A$ cannot produce a valid but *different* tag for a previously queried message, so the "new pair" condition simplifies to "new message").

Let $\text{Adv}^{\text{suf-cma}}_{\Pi}(A)$ denote the probability that $A$ wins the real security game (Game 0). We will bound this advantage using a reduction to the PRF security of $F$.

#### Reduction
We construct a PRF adversary $B$ that interacts with an oracle $\mathcal{O}$ (which is either $F(K, \cdot)$ or a truly random function $R: \mathcal{X} \rightarrow \mathcal{T}$). $B$ simulates the Tag oracle for $A$ as follows:
1. $B$ maintains a list $\mathcal{Q}$ of messages queried by $A$.
2. When $A$ queries a message $M_i$, $B$ queries its own oracle $\mathcal{O}(M_i)$, appends $M_i$ to $\mathcal{Q}$, and returns the response to $A$.
3. When $A$ outputs a candidate forgery $(M^*, \tau^*)$, $B$ checks if $\tau^* = \mathcal{O}(M^*)$ and $M^* \notin \mathcal{Q}$. If both conditions hold, $B$ outputs $1$ (indicating $F$ is pseudorandom); otherwise, $B$ outputs $0$.

$B$ runs in time essentially equal to $A$'s runtime plus linear overhead for maintaining $\mathcal{Q}$.

#### Game Analysis
The advantage of $B$ in distinguishing $F$ from a random function is:
$$
\text{Adv}^{\text{prf}}_{F}(B) = \left| \Pr[B^{F(K, \cdot)}(1^k) = 1] - \Pr[B^{R(\cdot)}(1^k) = 1] \right|
$$

- **Game 0 (Real World):** Here, $\mathcal{O} = F(K, \cdot)$. The simulation is perfect, so $\Pr[B^{F(K, \cdot)}(1^k) = 1] = \text{Adv}^{\text{suf-cma}}_{\Pi}(A)$.
- **Game 1 (Ideal World):** Here, $\mathcal{O} = R$. In this game, the responses to unqueried messages are uniformly distributed in $\mathcal{T}$ and independent of $A$'s view. Since $A$ outputs exactly one forgery $(M^*, \tau^*)$, the probability that $M^* \notin \mathcal{Q}$ and $\tau^* = R(M^*)$ is at most $q / |\mathcal{T}|$, where $q = |\mathcal{Q}|$ is the total number of queries $A$ makes to the oracle. (For any specific new message, the chance of guessing the random output is $1/|\mathcal{T}|$; taking the union bound over all possible messages $A$ might target yields the $q/|\mathcal{T}|$ bound).

Thus, $\Pr[B^{R(\cdot)}(1^k) = 1] \le \frac{q}{|\mathcal{T}|}$.

#### Concrete Security Bound
Substituting these probabilities into the definition of $B$'s advantage, we get:
$$
\text{Adv}^{\text{suf-cma}}_{\Pi}(A) \le \text{Adv}^{\text{prf}}_{F}(B) + \frac{q}{|\mathcal{T}|}
$$
This concludes the proof. The MAC scheme is strongly unforgeable as long as $F$ is a secure PRF and the tag space $\mathcal{T}$ is sufficiently large.