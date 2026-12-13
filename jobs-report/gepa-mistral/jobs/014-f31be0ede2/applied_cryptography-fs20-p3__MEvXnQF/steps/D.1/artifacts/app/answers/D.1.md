# Problem 3 (25 points)

## Problem context

The textbook RSA encryption scheme has ciphertexts $C$ in which $C = M^e \bmod N$. Here $M$ is a message interpreted as a number between 0 and $N-1$, $(N, e)$ is the public encryption key, $d$ is the private decryption key, and $N = pq$ is a product of two primes $p$ and $q$.

## Question D.1 (1 point)

Describe the algorithm Dec for this scheme.

### Solution

The decryption algorithm (Dec) for the textbook RSA encryption scheme is designed to recover the original plaintext message $M$ from the ciphertext $C$. The algorithm leverages the mathematical properties of modular arithmetic and the RSA keys. Here is a step-by-step description of the Dec algorithm:

1. **Input:** The decryption algorithm takes two inputs: the ciphertext $C$ and the private decryption key $d$.

2. **Modular Exponentiation:** The core of the decryption process involves computing $M = C^d \bmod N$. This operation uses the private key $d$ and the modulus $N$.

3. **Output:** The result of the modular exponentiation is the original plaintext message $M$.

### Mathematical Basis

The RSA decryption algorithm relies on the mathematical relationship between the public and private keys. Specifically, the RSA keys satisfy the following property:

$$e \cdot d \equiv 1 \bmod \phi(N)$$

where $\phi(N) = (p-1)(q-1)$ is Euler's totient function, and $p$ and $q$ are the prime factors of $N$.

This relationship ensures that the decryption process correctly reverses the encryption process. The modular exponentiation $C^d \bmod N$ effectively recovers the original message $M$ because:

$$(M^e \bmod N)^d \bmod N = M^{e \cdot d} \bmod N = M^{k \cdot \phi(N) + 1} \bmod N = M \bmod N$

where $k$ is an integer such that $e \cdot d = k \cdot \phi(N) + 1$.

### Algorithm Summary

The Dec algorithm can be summarized as follows:

1. **Input:** Ciphertext $C$, private key $d$.
2. **Compute:** $M = C^d \bmod N$.
3. **Output:** Plaintext $M$.

This algorithm efficiently recovers the original plaintext message from the ciphertext using the private key, ensuring the confidentiality and integrity of the communicated data.