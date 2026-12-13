# Problem 3 (25 points)

## Problem context

The textbook RSA encryption scheme has ciphertexts $C$ in which $C = M^e \\bmod N$. Here $M$ is a message interpreted as a number between 0 and $N-1$, $(N, e)$ is the public encryption key, $d$ is the private decryption key, and $N = pq$ is a product of two primes $p$ and $q$.

## Question D.1 (1 point)

Describe the algorithm Dec for this scheme.

### Answer

The decryption algorithm (Dec) for the textbook RSA encryption scheme is as follows:

1. **Input:** The algorithm takes as input a ciphertext $C$ and the private decryption key $d$.

2. **Decryption Process:** The algorithm computes the plaintext message $M$ by raising the ciphertext $C$ to the power of $d$ modulo $N$. Mathematically, this is expressed as:
   
   \boxed{M = C^d \\bmod N}

3. **Output:** The algorithm outputs the plaintext message $M$.

The decryption process relies on the mathematical property that $(M^e)^d \\bmod N = M^{ed} \\bmod N = M^{k\\phi(N) + 1} \\bmod N = M$, where $\\phi(N)$ is Euler's totient function and $k$ is an integer. This property holds because $ed \\equiv 1 \\bmod \\phi(N)$ due to the choice of $d$ as the modular inverse of $e$ modulo $\\phi(N)$. Thus, the decryption algorithm correctly recovers the original plaintext message $M$ from the ciphertext $C$.