### Problem 3: RSA Encryption

#### Question D.2: Relationship Between RSA Security and Integer Factorisation

The security of the textbook RSA encryption scheme is closely related to the difficulty of the integer factorisation problem. Below is a detailed explanation of this relationship:

#### Integer Factorisation Problem

The integer factorisation problem is the task of decomposing a composite integer into a product of smaller non-trivial integers, specifically prime factors. For example, given a composite number $N$, the goal is to find two prime numbers $p$ and $q$ such that $N = pq$.

#### RSA Security

The security of the RSA encryption scheme relies on the assumption that the integer factorisation problem is computationally hard for large integers. Specifically, the security of RSA is based on the following mathematical properties:

1. **Modulus ($N$)**: The modulus $N$ is the product of two large prime numbers $p$ and $q$. The security of RSA depends on the difficulty of factoring $N$ into its prime components.

2. **Public and Private Keys**: The public key consists of the modulus $N$ and the public exponent $e$, while the private key consists of the modulus $N$ and the private exponent $d$. The private exponent $d$ is chosen such that $d$ is the modular inverse of $e$ modulo $\phi(N)$, where $\phi(N) = (p-1)(q-1)$.

3. **Encryption and Decryption**: The encryption process involves raising the plaintext message $M$ to the power of $e$ modulo $N$, resulting in the ciphertext $C = M^e \bmod N$. The decryption process involves raising the ciphertext $C$ to the power of $d$ modulo $N$, resulting in the plaintext message $M = C^d \bmod N$.

#### Relationship Between RSA Security and Integer Factorisation

The security of the RSA encryption scheme is based on the assumption that given the public key $(N, e)$, it is computationally infeasible to compute the private key $d$ without knowing the prime factors $p$ and $q$ of $N$. This assumption is justified by the difficulty of the integer factorisation problem for large integers.

1. **Breaking RSA**: An adversary who can factorise the modulus $N$ into its prime components $p$ and $q$ can compute the private key $d$ using the formula $d = e^{-1} \bmod \phi(N)$. This allows the adversary to decrypt any ciphertext encrypted with the corresponding public key, effectively breaking the RSA scheme.

2. **Security Reduction**: The security of RSA can be reduced to the hardness of the integer factorisation problem. Specifically, if there exists an efficient algorithm for factoring large integers, then RSA can be broken. Conversely, if RSA is secure, then the integer factorisation problem is believed to be hard.

#### Conclusion

The security of the RSA encryption scheme is directly related to the difficulty of the integer factorisation problem. The assumption that factoring large integers is computationally hard forms the foundation of RSA's security. As long as the integer factorisation problem remains intractable for large integers, RSA is considered secure against adversaries who do not possess the private key.