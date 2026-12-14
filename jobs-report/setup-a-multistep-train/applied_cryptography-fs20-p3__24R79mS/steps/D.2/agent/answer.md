```markdown
# Problem 3, Question D.2

## Relationship Between RSA Security and Integer Factorisation

The security of the RSA encryption scheme is based on the hardness of the integer factorisation problem. Here's the relationship between the two:

1. **Integer Factorisation Problem**: The integer factorisation problem is the task of decomposing a composite integer \( N \) into its prime factors. For RSA, \( N \) is the product of two large primes \( p \) and \( q \), i.e., \( N = pq \).

2. **RSA Key Generation**: During the key generation process, the public key consists of \( (N, e) \) and the private key consists of \( (N, d) \), where \( d \) is the modular multiplicative inverse of \( e \) modulo \( \phi(N) \). The value \( \phi(N) = (p-1)(q-1) \) is computed from the prime factors \( p \) and \( q \).

3. **Security Assumption**: The security of RSA relies on the assumption that given \( N \) and \( e \), it is computationally infeasible to compute \( d \) without knowing the prime factors \( p \) and \( q \). This is because \( d \) is derived from \( \phi(N) \), which in turn depends on \( p \) and \( q \).

4. **Breaking RSA**: If an adversary can factorise \( N \) into \( p \) and \( q \), they can compute \( \phi(N) \) and then derive the private key \( d \). With \( d \), the adversary can decrypt any ciphertext \( C \) to recover the plaintext \( M \), effectively breaking the RSA scheme.

5. **Reduction**: The security of RSA reduces to the hardness of the integer factorisation problem. Specifically, if there exists an efficient algorithm to factorise \( N \), then RSA is not secure. Conversely, if RSA is secure, then the integer factorisation problem is hard.

### Conclusion

The security of the RSA encryption scheme is directly related to the difficulty of the integer factorisation problem. As long as factorising large integers is computationally infeasible, RSA remains secure. Advances in factorisation algorithms or the discovery of efficient quantum algorithms (such as Shor's algorithm) could potentially break RSA, highlighting the importance of the integer factorisation problem in cryptography.
```
