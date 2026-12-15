# Problem 1B — Hash-Then-MAC Construction for Strong Unforgeability

## Construction

Given the hash function $H : \mathcal{X}' \to \mathcal{X}$ and the PRF-based MAC scheme from Part A, define the extended MAC scheme $(\text{KeyGen}, \text{Tag}', \text{Verify}')$ for messages in $\mathcal{X}'$ as:

- $\text{KeyGen}(1^\lambda)$: choose $K \xleftarrow{\$} \{0,1\}^k$ and output $K$.
- $\text{Tag}'(K, M)$: compute $t = H(M)$, then output $F(K, t) = F(K, H(M))$.
- $\text{Verify}'(K, M, \tau)$: output $1$ iff $\tau = F(K, H(M))$.

In compact notation:
$$\text{Tag}'(K, M) = F\bigl(K, H(M)\bigr).$$

---

## Required Property of $H$

The hash function $H$ must be **collision resistant**.

---

## Justification (Why Collision Resistance Suffices for Strong Unforgeability)

Suppose an adversary $\mathcal{A}$ achieves a SUF-CMA forgary against the scheme $(\text{KeyGen}, \text{Tag}', \text{Verify}')$. We analyze the forgery $(M^*, \tau^*)$ by considering whether a collision exists in $H$ among the queried messages.

Let the tag oracle return $\tau_i = F(K, H(M_i))$ for each query $M_i$ ($i = 1, \dots, q$). The adversary outputs a candidate $(M^*, \tau^*)$ and wins if $\tau^* = F(K, H(M^*))$ and $(M^*, \tau^*)$ was not returned by the oracle.

**Case 1: $H(M^*) = H(M_i)$ for some previously queried $M_i$.**

Then $F(K, H(M^*)) = F(K, H(M_i)) = \tau_i$, so the only valid tag for $M^*$ is $\tau_i$. The pair $(M^*, \tau_i)$ was not returned by the oracle (only $(M_i, \tau_i)$ was), so this is a valid strong forgary **only if** $M^* \neq M_i$. But $M^* \neq M_i$ with $H(M^*) = H(M_i)$ is precisely a collision in $H$.

**Case 2: $H(M^*) \neq H(M_i)$ for all $i = 1, \dots, q$.**

Then $H(M^*)$ is a value not used as an input to $F$ during the query phase. By the PRF security of $F$ (replacing $F(K, \cdot)$ with a random function $R$), the value $R(H(M^*))$ is uniform in $\mathcal{X}$ and independent of $\mathcal{A}$'s view. Thus $\mathcal{A}$ can guess it correctly with probability at most $1/|\mathcal{X}|$ (as in Part A).

**Bound:**

Let $\mathcal{A}$ make at most $q$ tag queries. There exists a collision-finding adversary $\mathcal{C}$ against $H$ and a PRF adversary $\mathcal{B}$ such that:

$$\text{Adv}^{\text{SUF-CMA}}_{\text{MAC}'}(\mathcal{A}) \;\leq\; \text{Adv}^{\text{PRF}}_{F}(\mathcal{B}) \;+\; \text{Adv}^{\text{CR}}_{H}(\mathcal{C}) \;+\; \frac{1}{|\mathcal{X}|}.$$

The reduction for collision resistance works by embedding a collision-finding challenge into the MAC challenge: the simulator $\mathcal{C}$ runs $\mathcal{A}$, answers tag queries honestly using a simulated PRF, and when $\mathcal{A}$ outputs $(M^*, \tau^*)$, checks whether a collision $H(M^*) = H(M_i)$ exists with some queried $M_i \neq M^*$. If so, it outputs $(M^*, M_i)$ as the collision.

**Therefore, collision resistance of $H$ is sufficient to ensure the resulting MAC scheme is strongly unforgeable.**
