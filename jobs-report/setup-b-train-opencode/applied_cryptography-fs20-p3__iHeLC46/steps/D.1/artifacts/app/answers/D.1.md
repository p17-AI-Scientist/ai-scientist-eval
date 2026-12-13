# Problem D – RSA Encryption

## Question D.1 (1 point)

**Decryption algorithm \(\mathsf{Dec}\) for textbook RSA**

Let the public key be \((N, e)\) with \(N = p\,q\) where \(p\) and \(q\) are distinct primes, and let the private key be the exponent \(d\) satisfying \(e\,d \equiv 1 \pmod{\varphi(N)}\) where \(\varphi(N) = (p-1)(q-1)\).

Given a ciphertext \(C \in \{0,\dots,N-1\}\) the decryption algorithm proceeds as follows:

1. **Compute the modular exponentiation**
   \[ M \gets C^{\,d}\;\bmod\; N. \]
   The result \(M\) is the recovered plaintext integer, which can then be interpreted as the original message (e.g., by converting the integer back to a byte string).

   *In practice* the exponentiation is performed efficiently using the Chinese Remainder Theorem (CRT):
   - Compute \(d_p = d \bmod (p-1)\) and \(d_q = d \bmod (q-1)\).
   - Compute the two partial decryptions
     \[ m_p = C^{d_p} \bmod p, \qquad m_q = C^{d_q} \bmod q. \]
   - Let \(q_{\text{inv}} = q^{-1} \bmod p\) (the modular inverse of \(q\) modulo \(p\)).
   - Recombine using CRT:
     \[ M = \bigl(m_q + q\,( (m_p - m_q)\,q_{\text{inv}} \bmod p)\bigr) \bmod N. \]
   This yields the same \(M\) as the direct exponentiation but is about four times faster because the modulus sizes are halved.

2. **Output** \(M\) as the plaintext.

The correctness of the algorithm follows from Euler’s theorem (or the Chinese Remainder Theorem): for any \(M\) with \(0 \le M < N\),
\[ M^{e d} \equiv M \pmod N, \]
so raising \(C = M^{e}\) to the private exponent \(d\) indeed recovers \(M\).
