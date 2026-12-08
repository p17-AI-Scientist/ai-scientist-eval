

# Problem 1, Question B: MAC Construction with Hashing

## Construction
We can construct a MAC scheme for messages in $\mathcal{X}'$ by first hashing the message and then applying the PRF $F$. For a key $K \in \{0, 1\}^k$ and a message $M \in \mathcal{X}'$, the Tag algorithm is defined as:
$$ \text{Tag}(K, M) = F(K, H(M)) $$

## Required Property of $H$
The hash function $H$ must be **collision-resistant**.

## Reasoning
Strong unforgeability requires that an adversary cannot produce a valid tag for any new message $M^*$ (one not previously queried). If $H$ is not collision-resistant, an adversary can efficiently find two distinct messages $M, M' \in \mathcal{X}'$ such that $H(M) = H(M')$. 

Suppose the adversary queries the MAC oracle for a tag on message $M$ and receives $T = F(K, H(M))$. Because $H(M) = H(M')$, the same tag $T$ is mathematically valid for $M'$ as well, since $F(K, H(M')) = F(K, H(M)) = T$. The adversary can then output the pair $(M', T)$ as a forgery. Since $M' \neq M$, this is a valid forgery for a new message. Thus, to prevent this type of tag-reuse attack, $H$ must be collision-resistant.