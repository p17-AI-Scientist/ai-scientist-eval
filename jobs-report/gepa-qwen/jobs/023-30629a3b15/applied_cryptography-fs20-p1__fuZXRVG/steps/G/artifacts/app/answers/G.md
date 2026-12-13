# Problem 1G: Attack on the Misconfigured Carter-Wegman MAC

## The Misconfigured Scheme

The correct Carter-Wegman construction adds the PRF and hash outputs:
$$\text{Tag}(K_1, K_2, N, M) = F(K_1, N) + H(K_2, M).$$

The developer instead **concatenates** them:
$$\text{Tag}'(K_1, K_2, N, M) = F(K_1, N) \,\|\, H(K_2, M),$$

where $\|$ denotes concatenation. The hash function is the polynomial hash:
$$\text{H}_{\text{xpoly}}(K, (a_1, \dots, a_v)) = K^{v+1} + a_1 K^v + \dots + a_v K,$$
with $K \in \mathbb{F}$ a field element and messages being vectors over $\mathbb{F}$.

## The Attack

The adversary makes **two queries** to the tag oracle, both using the **same nonce** $N$, but with **specially chosen messages**:

### Query 1: The all-zeros message

Choose $M_1 = (0, 0, \dots, 0)$ as a vector of length $v$ over $\mathbb{F}$. The tag is:
$$T_1 = F(K_1, N) \,\|\, H(K_2, M_1) = F(K_1, N) \,\|\, K_2^{v+1}.$$
(The hash evaluates to $K_2^{v+1}$ because all coefficients $a_i$ are zero.)

### Query 2: A one-spike message

Choose $M_2 = (a, 0, \dots, 0)$ as a vector of the same length $v$, where $a \in \mathbb{F}^*$ is any non-zero field element. The tag is:
$$T_2 = F(K_1, N) \,\|\, H(K_2, M_2) = F(K_1, N) \,\|\, (K_2^{v+1} + a \cdot K_2^v).$$

### Extracting the PRF output and hash evaluations

From either tag (both use the same nonce $N$), the adversary reads off the first part:
$$R = F(K_1, N) \in \mathcal{T} \quad \text{(the fixed-length PRF output).}$$

From the second parts of $T_1$ and $T_2$, the adversary knows:
$$\begin{aligned}
h_1 &= H(K_2, M_1) = K_2^{v+1}, \\
h_2 &= H(K_2, M_2) = K_2^{v+1} + a \cdot K_2^v.
\end{aligned}$$

### Recovering the hash key $K_2$

The adversary computes:
$$\begin{aligned}
K_2^{v+1} &= h_1 \quad \text{(directly known)}, \\
a \cdot K_2^v &= h_2 - h_1 \implies K_2^v = a^{-1} \cdot (h_2 - h_1) \quad \text{(field arithmetic)}, \\
K_2 &= K_2^{v+1} / K_2^v = h_1 / (a^{-1} \cdot (h_2 - h_1)) \quad \text{(computed in } \mathbb{F}\text{)}.
\end{aligned}$$

This recovers $K_2$ **exactly**, provided $K_2^v \neq 0$. If $K_2 = 0$, then $K_2^{v+1} = 0$ and $K_2^v = 0$, so $h_1 = 0$ and $h_2 = 0$; in that (negligible-probability) case the adversary learns nothing, but for random $K_2 \in \mathbb{F}$, $K_2 \neq 0$ with overwhelming probability.

### Forging for any message

Now that the adversary knows both $R = F(K_1, N)$ and $K_2$, they can forge a valid tag for **any message** $M^*$ (with the same nonce $N$):

1. Compute $H(K_2, M^*) = K_2^{v^*+1} + a^*_{1} K_2^{v^*} + \dots + a^*_{v^*} K_2$ where $M^* = (a^*_1, \dots, a^*_{v^*})$.
2. Output the forgery $(N, M^*, T^*)$ where $T^* = R \,\|\, H(K_2, M^*)$.

Verification passes because:
$$\text{Vfy}(K_1, K_2, N, M^*, T^*) = 1 \iff T^* = F(K_1, N) \,\|\, H(K_2, M^*) = R \,\|\, H(K_2, M^*),$$
which is exactly how $T^*$ was constructed. The forgery is valid and fresh because $M^* \neq M_1$ and $M^* \neq M_2$ (assuming $M^*$ was not one of the two query messages).

## Why the Attack Works: Concatenation vs. Addition

The attack exploits the **separation of internal components** introduced by concatenation. In the correct Carter-Wegman construction using addition $F(K_1, N) + H(K_2, M)$, the PRF output and hash output are mixed, so an adversary who knows the sum cannot recover either component individually. The DUHF property then prevents forgery.

With concatenation, however, the PRF output is simply the first $|\mathcal{T}|$ bits of the tag, and the hash output is the remainder. This leaks both components independently, breaking the security of the construction entirely. The polynomial structure of $\text{H}_{\text{xpoly}}$ then makes it straightforward to recover the hash key $K_2$ from just two evaluations — one at the zero polynomial and one at a monomial.
