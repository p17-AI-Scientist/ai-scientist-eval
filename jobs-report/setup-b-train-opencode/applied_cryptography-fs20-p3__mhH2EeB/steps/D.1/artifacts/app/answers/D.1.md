# Problem 3D.1 — The Decryption Algorithm for Textbook RSA

## Description of Dec

The decryption algorithm $\mathsf{Dec}$ for the textbook RSA scheme takes as input:

- the **private key** consisting of $(N, d)$, where $N = pq$ is the RSA modulus and $d \equiv e^{-1} \pmod{\phi(N)}$, and
- a **ciphertext** $C \in \mathbb{Z}_N$ (i.e., $0 \leq C < N$).

It outputs the **plaintext** $M \in \mathbb{Z}_N$ computed by the following operation:

$$
M \;=\; \mathsf{Dec}_{(N, d)}(C) \;=\; C^{\,d} \bmod N.
$$

## Explanation

Since $d$ is the modular multiplicative inverse of the encryption exponent $e$ modulo $\phi(N)$, we have $e \cdot d \equiv 1 \pmod{\phi(N)}$. Therefore there exists an integer $k$ such that $e \cdot d = 1 + k \cdot \phi(N)$.

Given that $C \equiv M^e \pmod{N}$ by the definition of encryption, decryption recovers $M$ as:

$$
C^{\,d} \;\equiv\; (M^e)^d \;\equiv\; M^{\,e d} \;\equiv\; M^{\,1 + k \cdot \phi(N)} \;\equiv\; M \cdot (M^{\phi(N)})^k \pmod{N}.
$$

By Euler's theorem (or, more precisely, by the Chinese Remainder Theorem to cover the case when $\gcd(M, N) \neq 1$), we have $M^{\phi(N)} \equiv 1 \pmod{N}$ for all $M \in \mathbb{Z}_N$. Hence $C^{\,d} \equiv M \pmod{N}$ unconditionally, and the output $M$ is correctly recovered.

## Pseudocode

```
Input:  private key (N, d), ciphertext C ∈ Z_N
Output: plaintext M ∈ Z_N

1: M ← C^d mod N
2: return M
```
