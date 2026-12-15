# Problem 3 – Applied Cryptography

## Question D.1 (1 point)

**RSA decryption algorithm \(\mathsf{Dec}\).**

Let the public key be \((N, e)\) with \(N = p q\) (where \(p\) and \(q\) are distinct primes) and let the private key be \(d\) such that
\[e d \equiv 1 \pmod{\varphi(N)}\quad\text{with}\quad \varphi(N) = (p-1)(q-1).\]

Given a ciphertext \(C \in \{0,1,\dots, N-1\}\), the decryption algorithm proceeds as follows:

1. **Modular exponentiation.** Compute
   \[M \gets C^{\,d} \bmod N.\]
   This can be performed efficiently with a square‑and‑multiply routine (or any other fast modular exponentiation method).

2. **Interpretation of the plaintext.** The integer \(M\) obtained in step 1 is the recovered message.  If the encryption scheme uses a padding scheme (e.g., OAEP) then the next step would be to remove the padding; in the textbook (unpadded) version the integer \(M\) itself is the message.

The correctness of RSA guarantees that for every message \(M\) with \(0 \le M < N\) we have
\[\bigl(M^{e}\bmod N\bigr)^{d}\bmod N = M,
\]
because \(e d \equiv 1 \pmod{\varphi(N)}\) and Euler’s theorem (or the Chinese Remainder Theorem) ensures that raising to the power \(e d\) is the identity modulo \(N\) on the set of residues coprime to \(N\); the equality also holds for the few residues not coprime to \(N\) due to the structure of the RSA modulus.

Thus \(\mathsf{Dec}_{d}(C) = C^{d}\bmod N\) correctly recovers the original plaintext \(M\) from the ciphertext \(C\).
