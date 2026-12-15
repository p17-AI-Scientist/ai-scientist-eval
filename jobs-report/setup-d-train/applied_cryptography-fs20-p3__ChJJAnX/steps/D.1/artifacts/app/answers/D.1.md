### Answer to Problem 3, Question D.1

The decryption algorithm (Dec) for the RSA encryption scheme is designed to reverse the encryption process and retrieve the original plaintext message $M$ from the ciphertext $C$. Given the ciphertext $C = M^e \bmod N$, the decryption algorithm computes the plaintext $M$ as follows:

1. **Input**: The ciphertext $C$ and the private key $d$.
2. **Process**: Compute $M = C^d \bmod N$.
3. **Output**: The plaintext message $M$.

The private key $d$ is the modular multiplicative inverse of the public exponent $e$ modulo $\phi(N)$, where $\phi(N) = (p-1)(q-1)$ and $N = pq$ is the product of two primes $p$ and $q$. This ensures that $d$ exists and is unique modulo $\phi(N)$.

The correctness of the decryption algorithm is guaranteed by the properties of modular arithmetic and the choice of $d$ as the modular inverse of $e$. Specifically, since $ed \equiv 1 \bmod \phi(N)$, it follows that $C^d \equiv M^{ed} \equiv M^{k\phi(N)+1} \equiv M \bmod N$ for some integer $k$. This ensures that the original message $M$ is recovered from the ciphertext $C$.

In summary, the decryption algorithm Dec for the RSA scheme is defined as:

$$\text{Dec}(C, d) = C^d \bmod N$$