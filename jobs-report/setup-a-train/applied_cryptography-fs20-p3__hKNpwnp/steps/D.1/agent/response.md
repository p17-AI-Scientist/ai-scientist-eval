

## Problem 3, Question D.1

The decryption algorithm $\text{Dec}$ for the textbook RSA scheme takes the private key and a ciphertext as input and is defined as follows:

1.  **Input:** The private decryption key $d$, the modulus $N$, and a ciphertext $C \in \{0, \dots, N-1\}$.
2.  **Computation:** Compute the plaintext $M$ by raising the ciphertext $C$ to the power of $d$ modulo $N$:
    $$ M \leftarrow C^d \bmod N $$
3.  **Output:** The recovered plaintext message $M$.

**Reasoning:**
The correctness of this algorithm relies on the mathematical relationship between the public exponent $e$ and the private exponent $d$. By definition in the RSA scheme, $d$ is chosen such that:
$$ ed \equiv 1 \pmod{\phi(N)} $$
where $\phi(N) = (p-1)(q-1)$ is Euler's totient function. This congruence implies that $ed = 1 + k\phi(N)$ for some integer $k$.

Substituting the encryption formula $C \equiv M^e \pmod N$ into the decryption operation:
$$ C^d \equiv (M^e)^d \equiv M^{ed} \equiv M^{1 + k\phi(N)} \equiv M \cdot (M^{\phi(N)})^k \pmod N $$
By Euler's Theorem, if $\gcd(M, N) = 1$, then $M^{\phi(N)} \equiv 1 \pmod N$. Substituting this back into the equation yields $C^d \equiv M \cdot 1^k \equiv M \pmod N$. While Euler's Theorem strictly requires the condition $\gcd(M, N) = 1$, it can be proven using the Chinese Remainder Theorem that the congruence $C^d \equiv M \pmod N$ holds for all $M \in \mathbb{Z}_N$, ensuring the algorithm always recovers the correct message.