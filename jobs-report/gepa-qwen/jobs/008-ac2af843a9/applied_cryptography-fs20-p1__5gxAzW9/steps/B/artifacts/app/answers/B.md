# Problem 1B — Hash-then-MAC Construction

## Construction

Given the PRF $F : \{0, 1\}^k \times \mathcal{X} \rightarrow \mathcal{T}$ and a hash function $H : \mathcal{X}' \rightarrow \mathcal{X}$, define the MAC scheme $(\text{Gen}', \text{Tag}', \text{Ver}')$ for messages in $\mathcal{X}'$ as:

- $\text{Gen}'$: Choose $K \xleftarrow{\$} \{0, 1\}^k$ (same key generation as in Part A).
- $\text{Tag}'(K, M) = F(K, H(M))$ for $M \in \mathcal{X}'$.
- $\text{Ver}'(K, M, T) = 1$ iff $T = F(K, H(M))$.

In words, the message $M \in \mathcal{X}'$ is first hashed down to $H(M) \in \mathcal{X}$, and then the PRF is applied to the hashed value.

---

## Required Property of $H$

The hash function $H$ must be **collision-resistant**.

Formally, for any PPT adversary $\mathcal{C}$ that outputs a pair $(M, M')$ with $M \neq M'$ and $H(M) = H(M')$, the collision-finding advantage:

$$\text{Adv}_{H}^{\text{coll}}(\mathcal{C}) = \Pr[H(M) = H(M') \wedge M \neq M']$$

must be negligible in the security parameter.

---

## Justification

We argue why collision resistance of $H$ is required by showing that **without** collision resistance, the MAC is trivially broken under strong unforgeability:

**Adversary $\mathcal{A}$ (when $H$ is not collision-resistant):**

1. Obtain a collision $(M_1, M_2)$ with $M_1 \neq M_2$ and $H(M_1) = H(M_2)$.
2. Query $\text{Tag}'(K, M_1)$ and receive $T_1 = F(K, H(M_1))$.
3. Output the forgery $(M_2, T_1)$.
4. Verification succeeds: $\text{Ver}'(K, M_2, T_1) = 1$ because $F(K, H(M_2)) = F(K, H(M_1)) = T_1$.
5. The pair $(M_2, T_1) \neq (M_1, T_1)$, so this is a **strong** forgery.

**Why the construction is secure (under the assumed properties):**

Under the assumption that $F$ is a secure PRF and $H$ is collision-resistant, the construction $\text{Tag}'(K, M) = F(K, H(M))$ is strongly unforgeable. The intuition is:

- For any **new message** $M^*$ not previously queried, either $H(M^*)$ is a new value (in which case $F(K, H(M^*))$ is unpredictable by the PRF security of $F$), or $H(M^*) = H(M_i)$ for some previously queried $M_i$ (in which case the tag is already known). Finding the latter case requires a collision in $H$.
- For a **previously queried message** $M_i$, the tag is deterministic: $\text{Tag}'(K, M_i) = F(K, H(M_i))$ is always the same value. An adversary cannot produce a different valid tag for $M_i$, so the strong unforgeability condition holds vacuously for replayed messages.

Thus, the two properties together — PRF security of $F$ and collision resistance of $H$ — guarantee strong unforgeability of the resulting MAC scheme.
