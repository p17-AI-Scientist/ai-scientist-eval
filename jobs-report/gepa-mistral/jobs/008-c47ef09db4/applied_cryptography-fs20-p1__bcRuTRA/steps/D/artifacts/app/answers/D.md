# Problem 1, Question D

## Syntax of Nonce-Based MAC Scheme

A nonce-based MAC scheme consists of three algorithms: KGen, Tag, and Vfy.

1. **KGen**: This algorithm generates a key $K$ from a key space $\{0, 1\}^k$. The key is used for both tagging and verification.
   $$\n   K \leftarrow \text{KGen}(1^k)\n   $$

2. **Tag**: This algorithm takes a key $K$, a message $M$, and a nonce $N$ to produce a tag $T$. The nonce ensures that each tag is unique for a given message.
   $$\n   T \leftarrow \text{Tag}(K, M, N)\n   $$

3. **Vfy**: This algorithm takes a key $K$, a message $M$, a nonce $N$, and a tag $T$ to verify the authenticity of the message. It returns true if the tag is valid and false otherwise.
   $$\n   b \leftarrow \text{Vfy}(K, M, N, T)\n   $$
   where $b \in \{0, 1\}$.

## Correctness of Nonce-Based MAC Scheme

The correctness of a nonce-based MAC scheme is defined in terms of the correctness of the Tag and Vfy algorithms.

1. **Correctness of Tag and Vfy**: For a correctly generated key $K$, a message $M$, and a nonce $N$, the tag $T$ produced by the Tag algorithm should be accepted by the Vfy algorithm. That is, for all $K \leftarrow \text{KGen}(1^k)$, all $M \in \mathcal{X}$, and all $N \in \mathcal{N}$, 
   $$\n   \text{Vfy}(K, M, N, \text{Tag}(K, M, N)) = 1\n   $$
   where $\mathcal{X}$ is the message space and $\mathcal{N}$ is the nonce space.

This ensures that the MAC scheme correctly verifies the authenticity of messages that have been tagged with the correct key and nonce.