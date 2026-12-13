# Problem 1B: MAC Construction Using a Hash Function and PRF

## Construction

Given a hash function $H : \mathcal{X}' \rightarrow \mathcal{X}$ and the PRF $F : \{0,1\}^k \times \mathcal{X} \rightarrow \mathcal{T}$ from Part A, the MAC scheme $\Pi' = (\mathsf{KeyGen}, \mathsf{Tag}', \mathsf{Verify}')$ for messages in $\mathcal{X}'$ is defined as follows:

- $\mathsf{KeyGen}$: choose $K \xleftarrow{\$} \{0,1\}^k$; output $K$.
- $\mathsf{Tag}'(K, M) = F(K, H(M))$ for $M \in \mathcal{X}'$.
- $\mathsf{Verify}'(K, M, T)$: output $1$ if and only if $T = F(K, H(M))$.

In words, the scheme first hashes the input message from $\mathcal{X}'$ down to $\mathcal{X}$, then applies the PRF $F$ as in Part A.

## Required Property of $H$

The hash function $H$ must be **collision-resistant**.

That is, no efficient adversary can find distinct messages $M, M' \in \mathcal{X}'$ such that $H(M) = H(M')$ with non-negligible probability.

## Justification

**Why collision resistance is necessary:** If $H$ is not collision-resistant, an adversary can efficiently find $M \neq M'$ with $H(M) = H(M')$. The adversary then:

1. Queries the $\mathsf{Tag}'$ oracle on $M$, receiving $T = F(K, H(M))$.
2. Outputs $(M', T)$ as a forgery.

This is a valid forgery because:
- **Validity:** $T = F(K, H(M)) = F(K, H(M'))$, so $\mathsf{Verify}'(K, M', T) = 1$.
- **Freshness (strong unforgeability):** $(M', T) \notin \mathsf{H}$ because the history only contains $(M, T)$ and $M' \neq M$.

Thus, without collision resistance of $H$, the scheme is not strongly unforgeable, even if $F$ is a secure PRF.

**Why collision resistance is sufficient:** If $H$ is collision-resistant, then the composed construction behaves as a secure MAC. Intuitively:
- $F$ is a PRF on domain $\mathcal{X}$, so as established in Part A, $\text{Tag}(K, X) = F(K, X)$ is strongly unforgeable over inputs $X \in \mathcal{X}$.
- Collision resistance of $H$ ensures that finding distinct messages $M \neq M'$ with $H(M) = H(M')$ is hard. Therefore, an adversary cannot exploit collisions to produce a valid tag on a new message, and the security of the underlying PRF $F$ carries through to the full scheme on $\mathcal{X}'$.

Formally, one can prove that if $F$ is a secure PRF and $H$ is collision-resistant, then any SUF-CMA adversary against $\Pi'$ either finds a collision in $H$ (breaking $H$) or produces a forgery against $F$ on the preimage point $H(M^*) \in \mathcal{X}$ (breaking $F$). By the security of $F$ from Part A, the adversary's advantage in forging against $F$ is bounded by $\mathsf{Adv}_{F}^{\mathsf{prf}}(B) + 1/|\mathcal{T}|$ for some efficient distinguisher $B$.
