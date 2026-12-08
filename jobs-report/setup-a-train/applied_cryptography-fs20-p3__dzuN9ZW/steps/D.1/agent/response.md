

### Question D.1

The decryption algorithm $\text{Dec}$ for textbook RSA is a deterministic computation that uses the secret key to invert the encryption function via modular exponentiation.

**Algorithm $\text{Dec}$:**
* **Input:** Secret key $sk = (N, d)$ and ciphertext $C \in \{0, 1, \dots, N-1\}$.
* **Output:** Plaintext message $M \in \{0, 1, \dots, N-1\}$.
* **Procedure:**
  1. Compute $M \leftarrow C^d \bmod N$.
  2. Return $M$.

**Rigorous Reasoning for Correctness:**
The algorithm correctly recovers $M$ due to the algebraic relationship between the public exponent $e$ and private exponent $d$. During key generation, $d$ is chosen as the modular multiplicative inverse of $e$ modulo $\phi(N)$, meaning $ed \equiv 1 \pmod{\phi(N)}$ where $\phi(N) = (p-1)(q-1)$. Consequently, there exists an integer $k$ such that $ed = 1 + k\phi(N)$.

When decryption is performed, the algorithm evaluates:
$$ M' = C^d \bmod N = (M^e \bmod N)^d \bmod N = M^{ed} \bmod N = M^{1 + k\phi(N)} \bmod N $$

For any $M \in \mathbb{Z}_N$ with $\gcd(M, N) = 1$, Euler's theorem guarantees $M^{\phi(N)} \equiv 1 \pmod N$. Thus, $M^{1 + k\phi(N)} \equiv M \cdot (M^{\phi(N)})^k \equiv M \cdot 1^k \equiv M \pmod N$.

In the edge case where $\gcd(M, N) \neq 1$ (i.e., $M$ is a multiple of $p$ or $q$), Euler's theorem does not apply directly, but the congruence $M^{ed} \equiv M \pmod N$ still holds. This can be proven by verifying that $M^{ed} \equiv M \pmod p$ and $M^{ed} \equiv M \pmod q$ using Fermat's Little Theorem. By the Chinese Remainder Theorem, since the congruence holds modulo both prime factors, it holds modulo their product $N$. Therefore, the deterministic operation $C^d \bmod N$ perfectly inverts encryption for all valid messages $M$.