# Question D.1: The Decryption Algorithm for Textbook RSA

## Decryption Algorithm

The decryption algorithm $\text{Dec}$ for textbook RSA is:

$$
\text{Dec}_{d}(C) = C^{d} \bmod N
$$

Given a ciphertext $C \in \{0, 1, \ldots, N-1\}$ and the private key $d$ (where $d \equiv e^{-1} \pmod{\phi(N)}$ and $\phi(N) = (p-1)(q-1)$), the algorithm computes $C$ raised to the power $d$ modulo $N$, yielding the plaintext message $M$.

### Correctness Justification

The correctness follows from the fact that $ed \equiv 1 \pmod{\phi(N)}$, so $ed = k\phi(N) + 1$ for some integer $k$. Therefore:

$$
C^d \bmod N = (M^e)^d \bmod N = M^{ed} \bmod N = M^{k\phi(N)+1} \bmod N
$$

By Euler's theorem (and a standard extension using the Chinese Remainder Theorem to cover all $M \in \mathbb{Z}_N$), we have $M^{k\phi(N)+1} \equiv M \pmod{N}$ for all $M \in \{0, 1, \ldots, N-1\}$. Thus:

$$
\text{Dec}_{d}(C) = M^{ed} \bmod N = M
$$

The original plaintext $M$ is recovered correctly.
