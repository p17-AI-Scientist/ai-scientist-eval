# Decryption Algorithm for Textbook RSA

## RSA Parameters

- Two distinct large primes $p$ and $q$
- Modulus $N = pq$
- Public encryption exponent $e$ such that $\gcd(e, \phi(N)) = 1$, where $\phi(N) = (p-1)(q-1)$
- Private decryption exponent $d$ such that $ed \equiv 1 \pmod{\phi(N)}$, i.e., $ed = 1 + k\phi(N)$ for some integer $k$
- Public key: $(N, e)$; Private key: $d$ (along with optionally $p, q$ for speedup)

## Algorithm `Dec`

**Input:** A ciphertext $C \in \mathbb{Z}_N$ (i.e., an integer with $0 \leq C < N$), and the private decryption key $d$.

**Output:** The plaintext message $M \in \mathbb{Z}_N$.

**Computation:**

1. Compute $M = C^d \bmod N$.

2. Return $M$.

## Correctness Justification

We show that for any message $M \in \mathbb{Z}_N$, decrypting the ciphertext $C \equiv M^e \pmod{N}$ recovers $M$. That is:

$$C^d \equiv (M^e)^d \equiv M^{ed} \equiv M \pmod{N}.$$

Since $ed \equiv 1 \pmod{\phi(N)}$, we have $ed = 1 + k\phi(N)$ for some integer $k \geq 0$. Thus:

$$M^{ed} \equiv M^{1 + k\phi(N)} \equiv M \cdot (M^{\phi(N)})^k \pmod{N}.$$

By Euler's theorem, if $\gcd(M, N) = 1$, then $M^{\phi(N)} \equiv 1 \pmod{N}$, giving $M^{ed} \equiv M \pmod{N}$.

If $\gcd(M, N) \neq 1$, since $N = pq$ with $p, q$ prime, we must have $M \equiv 0 \pmod{p}$ or $M \equiv 0 \pmod{q}$ (or both). The congruence $M^{ed} \equiv M \pmod{p}$ holds in all cases: if $p \nmid M$, then Euler's theorem gives $M^{ed} \equiv M \pmod{p}$; if $p \mid M$, then $M^{ed} \equiv 0 \equiv M \pmod{p}$. Similarly, $M^{ed} \equiv M \pmod{q}$. By the Chinese Remainder Theorem (since $p \neq q$), it follows that $M^{ed} \equiv M \pmod{N}$.

Hence $C^d \bmod N$ always recovers the original message $M$.
