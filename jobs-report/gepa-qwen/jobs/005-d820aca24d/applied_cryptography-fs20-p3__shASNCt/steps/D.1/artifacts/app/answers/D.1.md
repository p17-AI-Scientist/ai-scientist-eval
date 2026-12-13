# Problem 3, Question D.1 — The Decryption Algorithm for Textbook RSA

---

## The Decryption Algorithm

In textbook RSA, the decryption algorithm $\text{Dec}$ takes as input the **private key** $(N, d)$ and a **ciphertext** $C \in \{0, 1, \dots, N-1\}$, and computes:

$$
M \;=\; C^{\,d} \bmod N
$$

In other words, the algorithm is:

**Input:** Private key $(N, d)$, ciphertext $C \in \{0, \dots, N-1\}$
**Output:** Plaintext $M \in \{0, \dots, N-1\}$

$$
M \;=\; \text{ModExp}(C, d, N)
$$

where $\text{ModExp}$ denotes modular exponentiation.

---

## Why It Is Correct

The correctness of this decryption follows from Euler's theorem (or equivalently, the Chinese Remainder Theorem applied to the factorization $N = pq$).

By construction, the private exponent $d$ satisfies:

$$
e \cdot d \;\equiv\; 1 \pmod{\lambda(N)}
$$

where $\lambda(N) = \text{lcm}(p-1, q-1)$ is the Carmichael function of $N$. Therefore, there exists an integer $k$ such that:

$$
e \cdot d \;=\; 1 + k \cdot \lambda(N)
$$

For any message $M \in \{0, \dots, N-1\}$, we have:

$$
C^{\,d} \bmod N \;=\; \left(M^{\,e}\right)^{\,d} \bmod N \;=\; M^{\,e \cdot d} \bmod N \;=\; M^{\,1 + k \cdot \lambda(N)} \bmod N
$$

By Euler's theorem, $M^{\lambda(N)} \equiv 1 \pmod N$ for all $M$ coprime to $N$. A more careful argument (handling the cases where $M$ is a multiple of $p$ or $q$ separately) shows that $M^{\,1 + k \cdot \lambda(N)} \equiv M \pmod N$ holds for **all** $M \in \{0, \dots, N-1\}$. Hence:

$$
\text{Dec}_{(N,d)}(C) \;=\; M
$$

and decryption is perfectly correct.
