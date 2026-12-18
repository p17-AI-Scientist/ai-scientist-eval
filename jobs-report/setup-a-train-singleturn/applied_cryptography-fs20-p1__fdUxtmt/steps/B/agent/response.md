

### MAC Construction
To construct a MAC for messages in $\mathcal{X}'$, we define the tagging algorithm as:
$$ \text{Tag}(K, M) = F(K, H(M)) $$
for $K \in \{0, 1\}^k$ and $M \in \mathcal{X}'$. Verification checks if $T = F(K, H(M))$.

### Required Property of $H$
The hash function $H$ must be **collision-resistant**.

### Reasoning
Strong unforgeability requires that an adversary cannot produce a valid pair $(M^*, T^*)$ that was not previously output by the tagging algorithm, even if $M^*$ was previously queried (in which case $T^*$ must differ from the original tag).
1. **Preventing Message Collisions**: If $H$ is collision-resistant, the adversary cannot efficiently find two distinct messages $M_i \neq M_j$ such that $H(M_i) = H(M_j)$. Therefore, all tags issued to the adversary correspond to distinct internal inputs $x_i = H(M_i)$.
2. **Handling New Messages**: If the adversary attempts to forge on a message $M^*$ that was not previously queried, $x^* = H(M^*)$ represents a new input to the PRF $F$. Because $F$ is a PRF, $F(K, x^*)$ is pseudorandom, making it computationally infeasible to guess the correct tag $T^*$.
3. **Handling Previously Queried Messages**: If the adversary targets a previously queried message $M_i$, strong unforgeability requires producing a *new* tag $T^* \neq T_i$. However, $T_i = F(K, H(M_i))$, so any valid tag for $M_i$ must equal $F(K, H(M_i))$. Since $F$ is a PRF, its output is deterministic and pseudorandom, preventing the adversary from finding an alternative valid $T^*$. Any attempt to use a different message $M'$ such that $H(M') = H(M_i)$ would require finding a collision in $H$, which is infeasible.

Thus, combining a collision-resistant hash $H$ with a PRF $F$ ensures the resulting scheme is strongly unforgeable.