# Problem 1, Question A: Proof of Strong Unforgeability for PRF-based MAC

We prove that the MAC scheme constructed from a PRF $F : \{0, 1\}^k \times \mathcal{X} \rightarrow \mathcal{T}$ is strongly unforgeable by reduction to the PRF security of $F$.

## Definitions

- A MAC scheme is strongly unforgeable if no PPT adversary $A$ can produce a valid tag for a new message with non-negligible probability after seeing tags for messages of its choice.
- A function $F : \{0, 1\}^k \times \mathcal{X} \rightarrow \mathcal{T}$ is a PRF if it is indistinguishable from a truly random function when the key $K$ is chosen uniformly at random.

## Proof

Assume there exists a MAC adversary $A$ that can forge the MAC with probability $\epsilon$. We construct a PRF adversary $B$ that uses $A$ to distinguish $F_K$ from a random function.

1. **Adversary B's Setup**:
   - $B$ receives an oracle $\mathcal{O}$ that is either $F_K$ for a random $K$ or a truly random function.
   - $B$ initializes $A$ and simulates the MAC experiment for $A$.

2. **Simulating the MAC Experiment**:
   - When $A$ requests a tag for message $M_i$, $B$ queries $\mathcal{O}$ on $(K, M_i)$ and returns the result to $A$.
   - $B$ keeps track of all message-tag pairs $(M_i, T_i)$ it receives from $\mathcal{O}$.

3. **Handling $A$'s Forgery**:
   - When $A$ outputs a forgery $(M^*, T^*)$, $B$ checks if $M^*$ is fresh (i.e., not among the $M_i$'s).
   - If $M^*$ is fresh, $B$ queries $\mathcal{O}$ on $(K, M^*)$ and compares the result to $T^*$.
   - If they match, $B$ outputs 1 (indicating it believes $\mathcal{O}$ is $F_K$); otherwise, it outputs 0.

4. **Analyzing $B$'s Advantage**:
   - If $\mathcal{O}$ is $F_K$, then $A$'s forgery probability is at most $\epsilon$ by the strong unforgeability of the MAC.
   - If $\mathcal{O}$ is random, then $A$'s forgery probability is at most $\frac{1}{|\mathcal{T}|}$ (the probability of guessing a random tag).
   - The advantage of $B$ is at least $\epsilon - \frac{1}{|\mathcal{T}|}$.

## Security Bound

Let $\text{Adv}_{F, B}^{\text{prf}}$ denote the advantage of PRF adversary $B$. Then:

$$
\text{Adv}_{F, B}^{\text{prf}} \geq \epsilon - \frac{1}{|\mathcal{T}|}\n$$

Since $B$ runs in essentially the same time as $A$, we have:

$$
\text{Adv}_{A}^{\text{mac}} \leq \text{Adv}_{F, B}^{\text{prf}} + \frac{1}{|\mathcal{T}|}\n$$

By the security of the PRF $F$, $\text{Adv}_{F, B}^{\text{prf}}$ is negligible, so the MAC scheme is strongly unforgeable.

## Conclusion

The MAC scheme constructed from a PRF is strongly unforgeable, with a security bound that relates the MAC adversary's advantage to the PRF adversary's advantage. Specifically, the advantage of any MAC adversary $A$ is at most the advantage of the PRF adversary $B$ plus $\frac{1}{|\mathcal{T}|}$.