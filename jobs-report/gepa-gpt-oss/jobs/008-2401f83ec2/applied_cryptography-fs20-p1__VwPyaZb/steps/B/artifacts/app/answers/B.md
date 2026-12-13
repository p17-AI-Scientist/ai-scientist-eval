# Question B – Constructing a MAC for $\mathcal{X}'$

**Construction**

Let
- $F : \{0,1\}^k \times \mathcal{X} \rightarrow \mathcal{T}$ be the PRF‑based MAC from part A, i.e. $\text{Tag}_F(K,M)=F(K,M)$.
- $H : \mathcal{X}' \rightarrow \mathcal{X}$ be a hash function that maps the larger message space $\mathcal{X}'$ into the PRF domain $\mathcal{X}$.

Define a new MAC scheme $\Pi' = (\text{Tag}',\text{Vfy}')$ for messages $M'\in\mathcal{X}'$ as follows:

1. **Tag**
   $$\text{Tag}'(K, M') = F\bigl(K, H(M')\bigr).$$
   The signer first hashes the message with $H$ and then applies the original PRF‑based tag algorithm.

2. **Verification**
   $$\text{Vfy}'(K, M', T) = \begin{cases}
   1 & \text{if } T = F\bigl(K, H(M')\bigr) \\
   0 & \text{otherwise.}
   \end{cases}$$

**Required property of $H$**

For the resulting scheme to be **strongly unforgeable**, the hash function $H$ must be **collision‑resistant** on the domain $\mathcal{X}'$.  Formally, it should be computationally infeasible for any PPT adversary to find two distinct messages $M'_1 \neq M'_2$ such that $H(M'_1)=H(M'_2)$.

*Why collision resistance matters:*  If an adversary could obtain a valid tag $T = F(K, H(M'))$ for some message $M'$ and later output a different message $M''\neq M'$ with the same hash value, i.e. $H(M'') = H(M')$, the verification would accept $T$ for $M''$ as a valid forgery.  Collision resistance prevents this scenario, ensuring that a tag uniquely binds to the original message and thus preserving strong unforgeability of the combined MAC.

No further proof is required for this part of the exam.
