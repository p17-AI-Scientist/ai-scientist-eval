

### Decryption Algorithm for Textbook RSA

The decryption algorithm, denoted as $\text{Dec}_{sk}(C)$, takes as input the private key $sk = (N, d)$ and a ciphertext $C \in \mathbb{Z}_N$. The algorithm performs a single modular exponentiation to recover the plaintext $M$:

$$ M \leftarrow C^d \bmod N $$

### Reasoning for Correctness

To demonstrate why this algorithm is correct, we must show that $C^d \equiv M \pmod N$.

1.  **Key Relationship:** The encryption exponent $e$ and decryption exponent $d$ are chosen such that $ed \equiv 1 \pmod{\phi(N)}$, where $\phi(N) = (p-1)(q-1)$. This implies there exists an integer $k$ such that:
    $$ ed = k\phi(N) + 1 $$

2.  **Substitution:** Using the encryption definition $C \equiv M^e \pmod N$, we substitute $C$ into the decryption computation:
    $$ C^d \equiv (M^e)^d \equiv M^{ed} \pmod N $$
    Substituting $ed = k\phi(N) + 1$:
    $$ M^{ed} \equiv M^{k\phi(N) + 1} \equiv (M^{\phi(N)})^k \cdot M \pmod N $$

3.  **Case 1: $\gcd(M, N) = 1$**
    By Euler's theorem, since $M$ is coprime to $N$, $M^{\phi(N)} \equiv 1 \pmod N$. Therefore:
    $$ (M^{\phi(N)})^k \cdot M \equiv 1^k \cdot M \equiv M \pmod N $$

4.  **Case 2: $\gcd(M, N) \neq 1$**
    Since $N$ is the product of two distinct primes $p$ and $q$, if $M$ is not coprime to $N$, it must be divisible by $p$ or $q$ (but not both, unless $M=0$).
    *   If $M \equiv 0 \pmod p$, then $M^{ed} \equiv 0 \equiv M \pmod p$.
    *   If $\gcd(M, p) = 1$, then by Fermat's Little Theorem, $M^{p-1} \equiv 1 \pmod p$. Since $p-1$ divides $\phi(N)$, it follows that $M^{\phi(N)} \equiv 1 \pmod p$, leading to $M^{ed} \equiv M \pmod p$.
    *   The same logic applies modulo $q$.
    
    Since $M^{ed} \equiv M \pmod p$ and $M^{ed} \equiv M \pmod q$, and $p, q$ are distinct primes, by the Chinese Remainder Theorem, $M^{ed} \equiv M \pmod {pq}$, i.e., $M^{ed} \equiv M \pmod N$.

Thus, in all cases, the algorithm correctly recovers the original message $M$.