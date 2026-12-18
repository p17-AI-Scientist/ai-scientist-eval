The decryption algorithm Dec for the textbook RSA encryption scheme is defined as follows:

Given a ciphertext \( C \) and the private key \( d \), the algorithm Dec computes the plaintext \( M \) as:

\[ M = C^d \bmod N \]

Where:
- \( C \) is the ciphertext received.
- \( d \) is the private decryption key.
- \( N \) is the product of two primes \( p \) and \( q \), i.e., \( N = pq \).

This algorithm works because, by the properties of RSA, we have:

\[ (M^e)^d \equiv M^{ed} \equiv M^{k\phi(N) + 1} \equiv M \bmod N \]

Where \( \phi(N) \) is Euler's totient function, and \( ed \equiv 1 \bmod \phi(N) \). This ensures that the decryption process correctly recovers the original plaintext \( M \).
