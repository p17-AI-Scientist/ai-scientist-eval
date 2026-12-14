```markdown
# Problem 3, Question D.1

## Decryption Algorithm (Dec) for RSA

The decryption algorithm \( \text{Dec} \) for the RSA scheme takes a ciphertext \( C \) and the private key \( d \) to recover the original plaintext message \( M \). The algorithm works as follows:

1. **Input**: The ciphertext \( C \) and the private key \( d \).
2. **Decryption**: Compute the plaintext \( M \) as \( M = C^d \mod N \).
3. **Output**: Return the plaintext \( M \).

### Explanation

The RSA decryption process relies on the mathematical property that:

\[ (M^e \mod N)^d \mod N = M \]

This holds because \( d \) is the modular multiplicative inverse of \( e \) modulo \( \phi(N) \), where \( \phi \) is Euler's totient function. Specifically, \( ed \equiv 1 \mod \phi(N) \), which ensures that:

\[ M^{ed} \equiv M \mod N \]

Thus, the decryption algorithm correctly recovers the original plaintext message \( M \) from the ciphertext \( C \).

In summary, the decryption algorithm \( \text{Dec} \) for RSA is defined as:

\[ \text{Dec}_{d}(C) = C^d \mod N \]
```
