### Problem 3: RSA Encryption

#### Question D.2: Relationship Between RSA Security and Integer Factorisation

The security of the RSA encryption scheme is closely related to the difficulty of the integer factorisation problem. This relationship is fundamental to the security guarantees provided by RSA. Here is a detailed explanation of this relationship:

1. **Integer Factorisation Problem**: The integer factorisation problem involves finding the prime factors of a given integer. For a large composite number $N$, which is the product of two large prime numbers $p$ and $q$, finding $p$ and $q$ is computationally infeasible for current classical computers. This problem forms the basis of the security of the RSA scheme.

2. **RSA Key Generation**: In the RSA key generation process, the public key consists of the modulus $N$ and the public exponent $e$, while the private key consists of the private exponent $d$. The modulus $N$ is the product of two large prime numbers $p$ and $q$. The security of the RSA scheme relies on the fact that knowing $N$ does not reveal any information about the prime factors $p$ and $q$.

3. **Security Assumption**: The security of the RSA scheme is based on the assumption that an adversary cannot efficiently factorise the modulus $N$ into its prime components $p$ and $q$. This assumption is known as the RSA assumption. If an adversary could factorise $N$, they could derive the private key $d$ from the public key $(N, e)$, thereby breaking the encryption scheme.

4. **Breaking RSA**: To break the RSA scheme, an adversary would need to solve the integer factorisation problem for the modulus $N$. This involves finding the prime factors $p$ and $q$ of $N$. Once the prime factors are known, the adversary can compute the private key $d$ using the extended Euclidean algorithm and decrypt any ciphertext encrypted with the corresponding public key.

5. **Practical Implications**: The practical security of the RSA scheme depends on the choice of large prime numbers for $p$ and $q$. The larger the primes, the more computationally infeasible it becomes to factorise $N$. This ensures that the RSA scheme remains secure against attacks that rely on integer factorisation.

In summary, the security of the RSA encryption scheme is directly related to the difficulty of the integer factorisation problem. The RSA assumption states that an adversary cannot efficiently factorise the modulus $N$ into its prime components $p$ and $q$. This assumption underpins the security guarantees provided by the RSA scheme, making it a robust and widely used encryption algorithm.