# Question D.1 — Decryption Algorithm for Textbook RSA

## The Decryption Algorithm

Given the textbook RSA encryption scheme with public key $(N, e)$, private key $(N, d)$, and ciphertext $C$, the decryption algorithm $\text{Dec}_{(N, d)}(C)$ is defined as:

$$\text{Dec}_{(N, d)}(C) \equiv C^{d} \bmod N.$$

More formally, the algorithm proceeds as follows:

**Input:** A ciphertext $C \in \{0, 1, \dots, N-1\}$ and the private key $(N, d)$.

**Output:** The original plaintext message $M \in \{0, 1, \dots, N-1\}$.

**Steps:**

1. Compute $M \equiv C^{d} \bmod N$ using modular exponentiation (e.g., the square-and-multiply method).
2. Return $M$.

In pseudocode:

```
Dec(N, d, C):
    return C^d mod N
```

## Correctness Justification

The correctness of this decryption algorithm relies on the fact that $d$ is the modular multiplicative inverse of $e$ modulo $\lambda(N)$ (Carmichael's function) or equivalently modulo $\phi(N) = (p-1)(q-1)$. That is:

$$ed \equiv 1 \pmod{\lambda(N)},$$

which implies $ed = 1 + k\lambda(N)$ for some integer $k \geq 1$.

For any message $M \in \{0, 1, \dots, N-1\}$, we must show that

$$\left(M^{e}\right)^{d} \equiv M \pmod{N},$$

i.e., $M^{ed} \equiv M \pmod{N}$.

### Case 1: $\gcd(M, N) = 1$

Since $ed = 1 + k\lambda(N)$ and by definition $\lambda(N) = \operatorname{lcm}(p-1, q-1)$ divides $\phi(N)$, we have:

$$M^{ed} = M^{1 + k\lambda(N)} = M \cdot \left(M^{\lambda(N)}\right)^{k}.$$

By the properties of $\lambda(N)$ (Carmichael's theorem), for any $M$ with $\gcd(M, N) = 1$:

$$M^{\lambda(N)} \equiv 1 \pmod{N}.$$

Hence:

$$M^{ed} \equiv M \cdot 1^{k} \equiv M \pmod{N}.$$

### Case 2: $\gcd(M, N) \neq 1$

Since $N = pq$ is a product of two distinct primes, the only way $\gcd(M, N) \neq 1$ is if $M$ is a multiple of $p$ or a multiple of $q$ (but not both, since $0 < M < N$). Without loss of generality, assume $M \equiv 0 \pmod{p}$ (i.e., $p \mid M$). Then:

- **Modulo $p$:** $M^{ed} \equiv 0 \equiv M \pmod{p}$ (both are divisible by $p$).
- **Modulo $q$:** Since $q \nmid M$, we have $\gcd(M, q) = 1$, and as in Case 1:

  $$M^{ed} \equiv M \pmod{q}.$$

- **Combining:** By the Chinese Remainder Theorem, since $M^{ed} \equiv M$ modulo both $p$ and $q$, and $p$ and $q$ are coprime, it follows that:

  $$M^{ed} \equiv M \pmod{pq}, \quad \text{i.e.,} \quad M^{ed} \equiv M \pmod{N}.$$

The case where $q \mid M$ (but $p \nmid M$) is symmetric. The case $M = 0$ is trivially satisfied since $0^{ed} \equiv 0 \pmod{N}$.

## Conclusion

The textbook RSA decryption algorithm is simply:

$$M \equiv C^{d} \bmod N.$$

It correctly recovers the original message because $ed \equiv 1 \pmod{\lambda(N)}$, and Carmichael's theorem (together with the Chinese Remainder Theorem for the edge case $\gcd(M, N) \neq 1$) guarantees that $M^{ed} \equiv M \pmod{N}$ for all $M \in \{0, 1, \dots, N-1\}$.
