# Problem 3, Question D.1: RSA Decryption Algorithm

## Decryption Algorithm (Dec) for RSA

In the RSA encryption scheme, the decryption algorithm (Dec) is used to recover the original plaintext message \`M\` from the ciphertext \`C\`. Here's how the decryption algorithm works:

1. **Input**: The decryption algorithm takes as input a ciphertext \`C\` and the private key \`d\`.

2. **Decryption Process**: The algorithm computes the plaintext \`M\` by raising the ciphertext \`C\` to the power of the private key \`d\` modulo \`N\`. Mathematically, this is represented as:
   ```
   M = C^d \\bmod N
   ```
   where \`N\` is the product of two primes \`p\` and \`q\` (i.e., \`N = pq\`).

3. **Output**: The algorithm outputs the plaintext \`M\`.

## Explanation

The decryption process in RSA relies on the mathematical properties of modular arithmetic and the choice of the private key \`d\`. Specifically, the private key \`d\` is chosen such that:
```
d \\cdot e \\equiv 1 \\bmod \\phi(N)
```
where \`\\phi(N)\` is Euler's totient function, and \`e\` is the public exponent. This ensures that:
```
(M^e)^d \\equiv M \\bmod N
```
which means that encrypting and then decrypting a message with the RSA scheme will return the original message.
