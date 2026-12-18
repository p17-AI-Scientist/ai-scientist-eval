

The **Dec** algorithm for the textbook RSA scheme takes as input a ciphertext $C \in \{0, 1, \dots, N-1\}$ and the private key components $(N, d)$. It computes and outputs the plaintext message $M \in \mathbb{Z}_N$ using modular exponentiation:

$$
M \leftarrow C^d \bmod N
$$

By the RSA key generation property, $ed \equiv 1 \pmod{\phi(N)}$, which guarantees that $C^d \equiv (M^e)^d \equiv M^{1 + k\phi(N)} \equiv M \pmod N$ for all $M \in \{0, \dots, N-1\}$. Thus, the algorithm correctly recovers the original plaintext from the ciphertext.