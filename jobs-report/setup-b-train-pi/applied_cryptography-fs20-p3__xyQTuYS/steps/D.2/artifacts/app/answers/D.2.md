### Question D.2: Security of RSA and the Integer Factorisation Problem

The security of the RSA encryption scheme is closely related to the difficulty of the integer factorisation problem. Here's the relationship:

1. **RSA Problem:**
   - The RSA problem is the task of computing $M$ given $(C, e, N)$, where $C = M^e mod N$ and $N$ is the product of two large primes $p$ and $q$. Solving the RSA problem allows an adversary to decrypt the ciphertext without knowing the private key $d$.

2. **Integer Factorisation Problem:**
   - The integer factorisation problem is the task of finding the prime factors of a given integer $N$. In the context of RSA, this means finding the primes $p$ and $q$ such that $N = pq$.

3. **Relationship:**
   - If an adversary can solve the integer factorisation problem and find the prime factors $p$ and $q$ of $N$, they can compute the private key $d$. This is because the private key $d$ is derived from $e$ and $\phi(N) = (p-1)(q-1)$. Specifically, $d$ is the modular multiplicative inverse of $e$ modulo $\phi(N)$.
   - Once the adversary has the private key $d$, they can decrypt any ciphertext $C$ by computing $M = C^d mod N$, effectively breaking the RSA scheme.

4. **Conclusion:**
   - Therefore, the security of the RSA scheme relies on the assumption that the integer factorisation problem is computationally hard. As long as no efficient algorithm exists for factoring large integers, the RSA scheme remains secure against adversaries who do not know the private key.

In summary, the security of RSA is based on the conjecture that the integer factorisation problem is intractable for large integers, making it computationally infeasible for adversaries to derive the private key from the public key.