# Problem 3 — Question D.1: RSA Decryption Algorithm

## Description of the $\mathsf{Dec}$ Algorithm for Textbook RSA

In textbook RSA, the decryption algorithm $\mathsf{Dec}$ takes as input:

- The **secret decryption key** $d$ (the private exponent)
- The **ciphertext** $C \in \{0, 1, \dots, N-1\}$

It computes the plaintext $M$ as:

$$M = C^{\,d} \bmod N.$$

More formally, given a ciphertext $C$, the algorithm returns:

$$\mathsf{Dec}_{(d,\,N)}(C) \;=\; C^{\,d} \bmod N.$$

The output $M$ is a number in the range $[0, N-1]$, which is then interpreted as the original message.

---

## Why This Works (Correctness)

The correctness of RSA decryption follows from the relationship between the encryption exponent $e$ and the decryption exponent $d$. These satisfy:

$$e \cdot d \equiv 1 \pmod{\varphi(N)},$$

where $\varphi(N) = (p-1)(q-1)$ is Euler's totient function. Equivalently, there exists an integer $k$ such that $e \cdot d = 1 + k \cdot \varphi(N)$.

Therefore:

$$C^{\,d} \equiv (M^{\,e})^{\,d} \equiv M^{\,e \cdot d} \equiv M^{\,1 \;+\; k \cdot \varphi(N)} \pmod{N}.$$

By Euler's theorem (or, more generally, the Chinese Remainder Theorem analysis), for all $M \in \{0, 1, \dots, N-1\}$:

$$M^{\,1 \;+\; k \cdot \varphi(N)} \equiv M \pmod{N},$$

so $C^{\,d} \bmod N = M$, and decryption recovers the original message.
