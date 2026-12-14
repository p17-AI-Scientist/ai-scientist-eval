

# Problem 1B Answer

## Construction
To construct a MAC scheme for messages $M \in \mathcal{X}'$ using the hash function $H: \mathcal{X}' \rightarrow \mathcal{X}$ and the PRF $F: \{0, 1\}^k \times \mathcal{X} \rightarrow \mathcal{T}$, we define the Tag algorithm as the composition of $H$ and $F$:

$$ \text{Tag}(K, M) = F(K, H(M)) $$

The Verification algorithm checks if the provided tag matches the evaluation of the PRF on the hash of the message:

$$ \text{Verify}(K, M, T) = 1 \iff F(K, H(M)) = T $$

## Required Property
The hash function $H$ must be **collision-resistant**.

## Reasoning
Strong unforgeability requires that an adversary cannot produce a valid tag for a new message without knowing the key.

1.  **Necessity**: If $H$ is not collision-resistant, an adversary can efficiently find two distinct messages $M_1, M_2 \in \mathcal{X}'$ such that $H(M_1) = H(M_2)$. The adversary queries $M_1$ from the Tag oracle to obtain $T_1 = F(K, H(M_1))$ and then outputs $(M_2, T_1)$ as a forgery. Since $H(M_2) = H(M_1)$, verification succeeds because $F(K, H(M_2)) = T_1$. Furthermore, since $M_2 \neq M_1$, the pair $(M_2, T_1)$ is distinct from the queried pair $(M_1, T_1)$, constituting a valid strong forgery.
2.  **Sufficiency**: If $H$ is collision-resistant, any successful forgery $(M^*, T^*)$ must satisfy one of two conditions:
    *   $H(M^*)$ is a value not previously queried to the PRF $F$. In this case, the security relies on the pseudorandomness of $F$ (as established in Part A).
    *   $H(M^*)$ collides with $H(M_i)$ for some previously queried message $M_i$. Since $M^* \neq M_i$ (for a valid forgery), finding such an $M^*$ requires breaking the collision resistance of $H$.

Thus, collision resistance is the precise property required to ensure the scheme remains strongly unforgeable.