# Problem 1, Question E

## Security Notion for Nonce-Based MAC Schemes

A suitable security notion for nonce-based MAC schemes is **strong unforgeability**. This security notion ensures that an adversary cannot produce a valid tag for a new message and nonce pair, even if they have access to the tags of other message and nonce pairs.

### Strong Unforgeability

In the context of nonce-based MAC schemes, strong unforgeability can be defined as follows:

- **Definition**: A nonce-based MAC scheme is strongly unforgeable if an adversary, given access to a tagging oracle, cannot produce a valid tag for a message and nonce pair that it has not queried before. This means that the adversary cannot forge a tag for a new message and nonce pair with non-negligible probability.

- **Formal Definition**: Let $\text{Tag}$ be the tagging algorithm and $\text{Vfy}$ be the verification algorithm of the nonce-based MAC scheme. The scheme is strongly unforgeable if for any probabilistic polynomial-time adversary $A$, the advantage of $A$ in forging a valid tag is negligible. The advantage is defined as the probability that $A$ outputs a valid tag for a message and nonce pair that it has not queried before.

Mathematically, the advantage of the adversary $A$ can be expressed as:
$$\n\text{Adv}_{A}\^{\text{MAC}} = \Pr\left[\text{Vfy}(K, M, N, T) = 1 \mid (M, N, T) \notin \text{Queries}(A)\right]\n$$\nwhere $\text{Queries}(A)$ is the set of all message and nonce pairs that $A$ has queried to the tagging oracle.

This security notion is crucial for ensuring the integrity and authenticity of messages in nonce-based MAC schemes.