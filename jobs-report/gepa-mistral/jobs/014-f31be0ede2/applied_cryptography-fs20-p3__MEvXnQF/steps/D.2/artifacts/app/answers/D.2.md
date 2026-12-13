# Problem 3 (25 points)

## Problem context

The textbook RSA encryption scheme has ciphertexts $C$ in which $C = M^e \bmod N$. Here $M$ is a message interpreted as a number between 0 and $N-1$, $(N, e)$ is the public encryption key, $d$ is the private decryption key, and $N = pq$ is a product of two primes $p$ and $q$.

## Question D.2 (2 points)

Explain the relationship between the security of this scheme and the integer factorisation problem.

### Solution

The security of the textbook RSA encryption scheme is closely tied to the difficulty of the integer factorisation problem. Here is a detailed explanation of this relationship:

1. **RSA Key Generation:**
   - The RSA key generation process involves selecting two large prime numbers, $p$ and $q$, and computing their product $N = pq$. The public key consists of $(N, e)$, where $e$ is an integer chosen such that $e$ and $\phi(N)$ are coprime. Here, $\phi(N) = (p-1)(q-1)$ is Euler's totient function.
   - The private key $d$ is computed as the modular inverse of $e$ modulo $\phi(N)$, i.e., $d = e^{-1} \bmod \phi(N)$.

2. **Integer Factorisation Problem:**
   - The integer factorisation problem is the task of decomposing a large composite integer $N$ into its prime factors. For RSA, this means finding $p$ and $q$ given $N$.
   - The security of RSA relies on the assumption that the integer factorisation problem is computationally infeasible for large integers. This means that it is extremely difficult to factorise $N$ into $p$ and $q$ using currently known algorithms and computational resources.

3. **Security of RSA:**
   - The security of the RSA scheme is based on the fact that knowing the public key $(N, e)$ does not provide enough information to compute the private key $d$. To compute $d$, one needs to know $\phi(N)$, which in turn requires knowledge of $p$ and $q$.
   - If an adversary could efficiently factorise $N$ into $p$ and $q$, they could compute $\phi(N)$ and then derive the private key $d$. This would allow the adversary to decrypt any ciphertext encrypted with the corresponding public key, effectively breaking the RSA scheme.

4. **Mathematical Relationship:**
   - The RSA decryption process relies on the mathematical property that $(M^e)^d \bmod N = M$. This property holds because $e \cdot d \equiv 1 \bmod \phi(N)$.
   - If an adversary can factorise $N$ into $p$ and $q$, they can compute $\phi(N)$ and then find $d$ as the modular inverse of $e$ modulo $\phi(N)$. This would allow the adversary to decrypt any ciphertext without knowing the private key.

### Conclusion

The security of the RSA encryption scheme is directly related to the difficulty of the integer factorisation problem. As long as the integer factorisation problem remains computationally infeasible for large integers, the RSA scheme is considered secure. However, if an efficient algorithm for integer factorisation is discovered, the security of RSA would be compromised. Therefore, the security of RSA is based on the assumption that the integer factorisation problem is hard to solve, making RSA a robust and widely used encryption scheme.