# Problem 3 (25 points)

## Problem context

The textbook RSA encryption scheme has ciphertexts $C$ in which $C = M^e \\bmod N$. Here $M$ is a message interpreted as a number between 0 and $N-1$, $(N, e)$ is the public encryption key, $d$ is the private decryption key, and $N = pq$ is a product of two primes $p$ and $q$.

## Question D.2 (2 points)

Explain the relationship between the security of this scheme and the integer factorisation problem.

### Answer

The security of the textbook RSA encryption scheme is closely related to the difficulty of the integer factorization problem. Here's the relationship:

1. **RSA Problem:** The security of RSA relies on the assumption that the RSA problem is hard to solve. The RSA problem is defined as follows: given a public key $(N, e)$ and a ciphertext $C$, it is computationally difficult to find the corresponding plaintext $M$ such that $C \\equiv M^e \\bmod N$ without knowing the private key $d$.

2. **Integer Factorization Problem:** The integer factorization problem is the task of decomposing a large composite integer $N$ into its prime factors. In the context of RSA, $N$ is the product of two large primes $p$ and $q$.

3. **Relationship:** The security of RSA is based on the assumption that if an adversary can factorize $N$ into its prime factors $p$ and $q$, they can compute the private key $d$. This is because the private key $d$ is derived from the public key $(N, e)$ and the prime factors $p$ and $q$ using the formula $d \\equiv e^{-1} \\bmod \\phi(N)$, where $\\phi(N) = (p-1)(q-1)$ is Euler's totient function.

4. **Implications:** If an efficient algorithm for solving the integer factorization problem were discovered, it would break the RSA encryption scheme. Specifically, an adversary could factorize $N$ to obtain $p$ and $q$, compute the private key $d$, and then decrypt any ciphertext $C$ to recover the plaintext $M$. Conversely, if the RSA problem is hard to solve, it implies that the integer factorization problem is also hard, as solving the latter would solve the former.

5. **Conclusion:** Therefore, the security of the textbook RSA encryption scheme is directly related to the difficulty of the integer factorization problem. The assumption that factoring large integers is computationally infeasible underpins the security of RSA. This relationship highlights the importance of choosing large prime numbers for $p$ and $q$ to ensure the security of the RSA scheme.