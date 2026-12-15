# Problem 3D.1 — Textbook RSA Decryption Algorithm

## Decryption Algorithm

In the textbook RSA scheme, the **decryption algorithm** $\mathsf{Dec}$ takes as input:

- The **private key** $d$ (the RSA secret exponent), and
- A **ciphertext** $C$ (an integer in the range $0 \leq C < N$).

It outputs the **plaintext message** $M$ by computing:

$$
M \;=\; C^{\,d} \bmod N.
$$

## Formal Specification

$$
M \leftarrow \mathsf{Dec}_d(C) \;=\; C^d \bmod N.
$$

## Why This Works (Correctness)

By construction of the RSA key pair, the secret exponent $d$ satisfies:

$$
e \cdot d \equiv 1 \pmod{\phi(N)},
$$

where $\phi(N) = (p-1)(q-1)$. Hence there exists an integer $k$ such that:

$$
e \cdot d \;=\; 1 + k \cdot \phi(N).
$$

For a message $M \in \mathbb{Z}_N^*$ (i.e., $\gcd(M, N) = 1$), decryption recovers the original message by Euler's theorem:

$$
M' \;=\; C^d \bmod N \;\equiv\; (M^e)^d \;\equiv\; M^{\,ed} \;\equiv\; M^{\,1 + k\phi(N)} \;\equiv\; M \cdot (M^{\phi(N)})^k \;\equiv\; M \cdot 1^k \;\equiv\; M \pmod{N}.
$$

Thus $M' = M$, and decryption correctly recovers the plaintext.

When $M \in \mathbb{Z}_N$ but not necessarily in $\mathbb{Z}_N^*$ (i.e., $\gcd(M, N) \neq 1$), correctness still holds by the Chinese Remainder Theorem: both $M^{ed} \equiv M \pmod{p}$ and $M^{ed} \equiv M \pmod{q}$ are easily verified, and therefore $M^{ed} \equiv M \pmod{N}$.

## Note on Textbook RSA

In practice, textbook RSA is **never used directly** because it is deterministic, malleable, and vulnerable to several attacks. Real-world implementations (e.g., RSA-OAEP) use randomized padding before the modular exponentiation. The algorithm $\mathsf{Dec}(C) = C^d \bmod N$ is the core mathematical operation used by all RSA-based schemes, but the actual ciphertext $C$ and plaintext $M$ operate on padded data rather than raw messages.
