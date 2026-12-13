# Answer to Problem 1 (B)

**Construction**

Let
- $H : \mathcal{X}' \rightarrow \mathcal{X}$ be a hash function,
- $F : \{0,1\}^k \times \mathcal{X} \rightarrow \mathcal{T}$ be the PRF used in part (a).

Define the MAC scheme $\Pi' = (\text{KeyGen}',\text{Tag}',\text{Ver}')$ for messages $M' \in \mathcal{X}'$ as follows:

1. **Key generation** – exactly as in part (a): sample a secret key $K \xleftarrow{\$} \{0,1\}^k$.
2. **Tag** – for a message $M' \in \mathcal{X}'$ compute
   $$\text{Tag}'_K(M') \;=\; F\bigl(K,\, H(M')\bigr).$$
3. **Verification** – on input $(M',T)$ accept iff
   $$T = F\bigl(K,\, H(M')\bigr).$$

**Required property of $H$**

To retain strong unforgeability we need that an adversary cannot find two *distinct* inputs $M'_1 \neq M'_2$ that collide under $H$, i.e.
$$H(M'_1) = H(M'_2).$$
Thus $H$ must be **collision‑resistant** (no efficient algorithm can produce a non‑trivial pair $M'_1 \neq M'_2$ with the same hash).  Collision resistance guarantees that a forgery on the MAC for $\mathcal{X}'$ would imply a forgery on the underlying MAC for $\mathcal{X}$, and consequently reduces to breaking the PRF security.

*No formal proof is required, only the property statement.*
