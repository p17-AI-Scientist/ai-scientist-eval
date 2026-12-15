### Answer to Problem 3, Question D.2

The relationship between the security of the RSA encryption scheme and the integer factorisation problem is fundamental. The security of RSA relies on the assumption that factoring the product of two large primes is computationally infeasible for an adversary. Here's a detailed explanation:

1. **RSA Key Generation**:
   - The RSA scheme involves generating a public key $(N, e)$ and a private key $d$. 
   - $N$ is the product of two large primes $p$ and $q$, i.e., $N = pq$. 
   - The public exponent $e$ is chosen such that it is coprime with $\phi(N) = (p-1)(q-1)$. 
   - The private exponent $d$ is the modular multiplicative inverse of $e$ modulo $\phi(N)$.

2. **Security Assumption**:
   - The security of RSA is based on the hardness of the integer factorisation problem. 
   - If an adversary can factor $N$ into its prime components $p$ and $q$, they can compute $\phi(N)$ and subsequently determine the private key $d$.

3. **Breaking RSA via Factorisation**:
   - Given $N$ and $e$, if an adversary can factor $N$ into $p$ and $q$, they can compute $\phi(N) = (p-1)(q-1)$. 
   - With $\phi(N)$ known, the adversary can compute the private key $d$ as the modular inverse of $e$ modulo $\phi(N)$. 
   - Once $d$ is known, the adversary can decrypt any ciphertext $C$ by computing $M = C^d \bmod N$, effectively breaking the RSA scheme.

4. **Implications**:
   - The difficulty of factoring large integers ensures that the private key $d$ remains secure as long as $N$ cannot be factored. 
   - Advances in factorisation algorithms or computational power that make factoring feasible would compromise the security of RSA.

In summary, the security of the RSA encryption scheme is directly related to the difficulty of the integer factorisation problem. As long as factoring large integers remains computationally infeasible, RSA remains secure. This relationship underscores the importance of choosing large prime numbers for $p$ and $q$ to ensure the robustness of the RSA cryptosystem.