# Problem 1B — PRF + Hash MAC Construction

## Construction

Given a PRF $F : \{0,1\}^k \times \mathcal{X} \to \mathcal{T}$ and a hash function $H : \mathcal{X}' \to \mathcal{X}$, define the MAC for messages $M' \in \mathcal{X}'$ as:

- $\textsf{KeyGen}$: pick $K \xleftarrow{\$} \{0,1\}^k$.
- $\textsf{Tag}(K, M') = F\bigl(K,\, H(M')\bigr)$ for $M' \in \mathcal{X}'$.
- $\textsf{Verify}(K, M', T) = [T = F(K, H(M'))]$.

This is the **HASH-then-PRF** (or "prefix-MAC") construction.

---

## Required Property of $H$

$H$ must be **second-preimage resistant** (also called *weak collision resistant* or *target collision resistant*):

> For any probabilistic polynomial-time adversary, given $K$ (or even not given $K$) and a challenge message $M' \xleftarrow{\$} \mathcal{X}'$, it is infeasible to find $M'^* \neq M'$ such that $H(M'^*) = H(M')$.

---

## Reasoning

We reduce the strong unforgeability of the MAC to: (i) the PRF security of $F$, and (ii) second-preimage resistance of $H$.

Suppose there exists a MAC adversary $A$ that forges a tag $(M'^*, T^*)$ with non-negligible advantage. By the SUF condition, $(M'^*, T^*)$ is fresh — i.e., it was never returned by the tagging oracle.

Case analysis on the forgery:

**Case 1:** $M'^*$ was never queried by $A$. Then $M'^*$ is a new message. If $H(M'^*)$ is also a new input to $F$ (i.e., $H(M'^*) \neq H(M'_i)$ for all queried $M'_i$), then $T^* = F(K, H(M'^*))$ is the PRF evaluation on a fresh input, and producing it is exactly the SUF-CMA advantage of forging on a fresh PRF input — bounded by $\mathbf{Adv}_B^{\mathsf{prf}}$ from Part A.

**Case 2:** $M'^*$ was never queried but $H(M'^*) = H(M'_i)$ for some previously queried $M'_i$. Then $T^* = F(K, H(M'^*)) = F(K, H(M'_i)) = T_i$, the same tag that the oracle returned for $M'_i$. Since $M'^* \neq M'_i$, the pair $(M'^*, T^*)$ is distinct from $(M'_i, T_i)$, so this **is** a valid SUF forgery. But this means the adversary found a second preimage of $M'_i$ under $H$ — contradicting second-preimage resistance of $H$.

**Case 3:** $M'^*$ was previously queried, i.e., $M'^* = M'_j$ for some $j$. Then SUF requires $T^* \neq T_j = F(K, H(M'_j))$. But success requires $T^* = F(K, H(M'^*)) = F(K, H(M'_j)) = T_j$, a contradiction. So this case never yields a forgery.

Therefore, any successful forgery must fall into Case 1 or Case 2. The adversary's advantage is bounded by the PRF advantage (Case 1) plus the advantage of breaking second-preimage resistance of $H$ (Case 2):

$$
\mathbf{Adv}_A^{\mathsf{suf}} \leq \mathbf{Adv}_B^{\mathsf{prf}} + \frac{q}{|\mathcal{T}|} + \mathbf{Adv}_{H}^{\mathsf{2pr}},
$$

where $\mathbf{Adv}_{H}^{\mathsf{2pr}}$ is the second-preimage resistance advantage of $H$.

**Why collision resistance is not needed here:** Collision resistance requires infeasibility of finding *any* pair $(M'_1, M'_2)$ with $H(M'_1) = H(M'_2)$. Second-preimage resistance is strictly weaker and sufficient here, because the adversary learns specific messages $M'_i$ from the oracle and only needs to avoid producing a second preimage of each one individually.
