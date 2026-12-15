# Answer to Problem D.1

**RSA decryption algorithm \(\mathsf{Dec}\)**

Let the public key be \((N, e)\) with \(N = p q\) where \(p\) and \(q\) are distinct primes, and let the private key be \(d\) satisfying
\[ e d \equiv 1 \pmod{\phi(N)} \qquad\text{where } \phi(N) = (p-1)(q-1). \]

Given a ciphertext \(C\) where \(0 \le C < N\), the decryption algorithm proceeds as follows:

1. **Input**: ciphertext \(C\) and private key \(d\) (together with \(N\)).
2. **Compute the plaintext number**:
   \[ M \gets C^{\,d} \bmod N. \]
   This exponentiation is performed with modular exponentiation (e.g., square‑and‑multiply) to keep intermediate values bounded.
3. **Output**: the integer \(M\).  In a complete RSA scheme this integer is then interpreted (or un‑padded) as the original message \(m\).

The correctness of RSA guarantees that for any message \(M\) in \([0, N-1]\) we have
\[ \mathsf{Dec}_{d}( \mathsf{Enc}_{e}(M) ) = (M^{e})^{d} \bmod N = M^{ed} \bmod N = M, \]
because \(ed \equiv 1 \pmod{\phi(N)}\) and Euler's theorem (or the Chinese Remainder Theorem) ensures the exponentiation reduces to the identity modulo \(N\).