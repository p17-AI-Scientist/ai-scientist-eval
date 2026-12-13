### Question D.2 (2 points)

Explain the relationship between the security of this scheme and the integer factorisation problem.

### Answer

The security of the RSA encryption scheme is based on the computational difficulty of the integer factorisation problem. Here is the relationship between the security of the RSA scheme and the integer factorisation problem:

1. **Key Generation**:
   - In the RSA scheme, the public key consists of a modulus $N$ and an encryption exponent $e$. The modulus $N$ is the product of two large prime numbers $p$ and $q$, i.e., $N = pq$. The private key consists of the modulus $N$ and a decryption exponent $d$, which is the modular inverse of $e$ modulo $\phi(N)$, where $\phi(N) = (p-1)(q-1)$.

2. **Integer Factorisation Problem**:
   - The integer factorisation problem is the task of decomposing a composite integer $N$ into its prime factors. For RSA, $N$ is the product of two large primes $p$ and $q$. The security of RSA relies on the assumption that factoring $N$ into $p$ and $q$ is computationally infeasible for sufficiently large primes.

3. **Security Assumption**:
   - The security of the RSA scheme is based on the assumption that if an adversary can factor $N$ into $p$ and $q$, they can compute the private key $d$ from the public key $(N, e)$. This is because knowing $p$ and $q$ allows the adversary to compute $\(\phi(N) = (p-1)(q-1)\)$ and then find $d$ as the modular inverse of $e$ modulo $\(\phi(N)\)$.

4. **Breaking RSA**:
   - If an efficient algorithm for solving the integer factorisation problem is discovered, it would break the RSA scheme. Specifically, an adversary could factor $N$ to find $p$ and $q$, compute $d$, and then decrypt any ciphertext encrypted with the corresponding public key.

5. **Practical Implications**:
   - The security of RSA depends on the choice of large prime numbers $p$ and $q$. As computational power increases, the size of the primes must also increase to maintain security. Current recommendations suggest using primes of at least 1024 bits for secure RSA implementations.

In summary, the security of the RSA encryption scheme is directly related to the difficulty of the integer factorisation problem. The assumption that factoring large integers is computationally infeasible underpins the security of RSA. If the integer factorisation problem can be solved efficiently, the RSA scheme would be compromised.