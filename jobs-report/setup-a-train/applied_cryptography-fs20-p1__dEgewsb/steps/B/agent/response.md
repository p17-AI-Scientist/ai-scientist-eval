

## Question B

**Construction:**
We use a Hash-then-MAC approach. For a message $M' \in \mathcal{X}'$, the Tag algorithm is defined as:
$$ \text{Tag}(K, M') = F(K, H(M')) $$
where $K \in \{0, 1\}^k$ is the secret key. Verification simply recomputes the tag and checks for equality.

**Required Property of $H$:**
The hash function $H$ must be **collision-resistant**.

**Reasoning:**
Strong unforgeability requires that an adversary cannot produce a valid tag for any message that they have not previously queried. If $H$ is not collision-resistant, an adversary can efficiently find two distinct messages $M'_1, M'_2 \in \mathcal{X}'$ such that $H(M'_1) = H(M'_2)$. 

The adversary queries the signing oracle on $M'_1$ to obtain a valid tag $T = F(K, H(M'_1))$. Due to the collision, $T = F(K, H(M'_2))$, so $T$ is also a valid tag for $M'_2$. The adversary then outputs $(M'_2, T)$ as a forgery. Since $M'_2$ was never queried to the signing oracle, this constitutes a successful strong forgery. Therefore, collision resistance of $H$ is strictly required to prevent this trivial attack and ensure the resulting MAC scheme remains strongly unforgeable.