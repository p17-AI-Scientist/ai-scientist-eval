# Problem 3, Question D.1

## Decryption Algorithm (Dec) for RSA

The decryption algorithm (Dec) for the RSA encryption scheme is used to recover the original plaintext message \[ M \] from the ciphertext \[ C \]. Here's a step-by-step description of the algorithm:

1. **Input**: The decryption algorithm takes two inputs:
   - The ciphertext \[ C \], where \[ C = M^e \bmod N \].
   - The private key \[ d \], which is the modular multiplicative inverse of \[ e \] modulo \[ \phi(N) \], where \[ \phi(N) = (p-1)(q-1) \] and \[ p \] and \[ q \] are the prime factors of \[ N \].

2. **Decryption Process**: The decryption process involves computing the plaintext \[ M \] by raising the ciphertext \[ C \] to the power of \[ d \] modulo \[ N \]. Mathematically, this is expressed as:
   \[\n   M = C^d \bmod N\n   \]

3. **Output**: The output of the decryption algorithm is the original plaintext message \[ M \], which is a number between 0 and \[ N-1 \].

### Explanation

The RSA decryption algorithm works because of the mathematical properties of modular arithmetic and the choice of the private key \[ d \]. Specifically, the private key \[ d \] is chosen such that:
\[\n   e \cdot d \equiv 1 \bmod \phi(N)\n\]
\nThis ensures that:
\[\n   (M^e)^d \equiv M \bmod N\n\]
\nThus, applying the decryption algorithm to the ciphertext \[ C \] recovers the original plaintext \[ M \].

### Summary

The decryption algorithm (Dec) for the RSA scheme can be summarized as follows:
1. Take the ciphertext \[ C \] and the private key \[ d \] as input.
2. Compute \[ M = C^d \bmod N \].
3. Output the plaintext \[ M \].

This algorithm efficiently recovers the original plaintext message from the ciphertext using the private key.