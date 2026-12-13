# Problem D.1 — RSA Decryption Algorithm

## Decryption Algorithm for Textbook RSA

In the textbook RSA encryption scheme, the decryption algorithm **Dec** is defined as follows:

---

### Input
- A ciphertext $C \in \{0, 1, \ldots, N-1\}$
- The private key $(N, d)$, where $N = pq$ is the modulus and $d$ is the decryption exponent satisfying $e \cdot d \equiv 1 \pmod{\varphi(N)}$ (i.e., $d \equiv e^{-1} \pmod{\varphi(N)}$)

### Output
- The plaintext message $M \in \{0, 1, \ldots, N-1\}$

### Computation
$$
M = C^d \bmod N
$$

That is, the algorithm computes the ciphertext raised to the power of the private exponent $d$, modulo the RSA modulus $N$.

### Pseudocode

```
Dec((N, d), C):
    return C^d mod N
```

---

## Why This Works (Correctness Justification)

The correctness of textbook RSA decryption follows from the fact that $e \cdot d \equiv 1 \pmod{\varphi(N)}$, which means there exists an integer $k$ such that:

$$
e \cdot d = 1 + k \cdot \varphi(N)
$$

For any message $M \in \{0, 1, \ldots, N-1\}$:

$$
C^d \equiv (M^e)^d \equiv M^{e \cdot d} \equiv M^{1 + k \cdot \varphi(N)} \equiv M \cdot (M^{\varphi(N)})^k \pmod{N}
$$

By Euler's theorem (or equivalently, by the Chinese Remainder Theorem applied modulo $p$ and $q$ separately):
- If $\gcd(M, N) = 1$, then $M^{\varphi(N)} \equiv 1 \pmod{N}$, so $M \cdot (M^{\varphi(N)})^k \equiv M \cdot 1^k \equiv M \pmod{N}$.
- If $\gcd(M, N) \neq 1$, the same conclusion follows by considering the congruences modulo $p$ and modulo $q$ individually (since $p$ and $q$ are primes), and then combining them via the Chinese Remainder Theorem.

In either case, $C^d \bmod N = M$, so decryption correctly recovers the original message.
