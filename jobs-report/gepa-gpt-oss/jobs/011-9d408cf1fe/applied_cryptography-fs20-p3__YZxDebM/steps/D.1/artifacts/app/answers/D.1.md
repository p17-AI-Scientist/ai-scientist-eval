# Problem D – Question D.1

**Decryption algorithm \(\text{Dec}\) for textbook RSA**

Let the RSA public key be \((N, e)\) and the private key be \(d\) where \(N = p q\) for distinct primes \(p\) and \(q\) and \(e d \equiv 1 \pmod{\phi(N)}\) with \(\phi(N) = (p-1)(q-1)\).

The ciphertext space is \(\mathcal{C}=\{0,1,\dots,N-1\}\) and a ciphertext is produced as

\[ C \equiv M^{e} \pmod{N} \]

for a message \(M\) in the same range.

### Decryption algorithm \(\text{Dec}\)
Input: private key \(d\) and a ciphertext \(C \in \mathcal{C}\).
Output: the plaintext message \(M\).

1. **Compute the modular exponentiation**
   \[ M \gets C^{d} \bmod N. \]
   This is performed using an efficient modular‑exponentiation routine (e.g., square‑and‑multiply) so that the computation runs in polynomial time in \(\log N\).

2. **Return \(M\)** as the recovered plaintext.

Correctness follows from Euler’s theorem and the choice of \(d\): for any valid message \(M\) we have

\[ M^{e d} \equiv M^{1 + k\,\phi(N)} \equiv M \pmod N, \]

where \(k\) is the integer such that \(e d = 1 + k\phi(N)\).  Hence the decryption step recovers the original message with probability 1.

---

*The algorithm described above is the standard RSA decryption routine used in textbooks and implementations.*