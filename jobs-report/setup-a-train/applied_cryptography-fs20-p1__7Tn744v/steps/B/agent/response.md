

The MAC scheme is constructed by composing the hash function $H$ with the PRF $F$. The Tag algorithm is defined as:
$$ \text{Tag}(K, M) = F(K, H(M)) $$
for a key $K \in \{0, 1\}^k$ and a message $M \in \mathcal{X}'$.

The property required of the hash function $H$ for the resulting MAC scheme to be strongly unforgeable is that **$H$ must be collision-resistant** (or, more strongly, that $H$ acts as a **random oracle**).

Collision resistance is necessary to prevent trivial strong forgeries: if $H$ is not collision-resistant, an adversary can find two distinct messages $M_1 \neq M_2$ such that $H(M_1) = H(M_2)$. By querying the tag for $M_1$, the adversary obtains $T = F(K, H(M_1))$ and can immediately output $(M_2, T)$ as a valid strong forgery. A random oracle assumption is typically used to prove the full security (pseudorandomness) of the composition.