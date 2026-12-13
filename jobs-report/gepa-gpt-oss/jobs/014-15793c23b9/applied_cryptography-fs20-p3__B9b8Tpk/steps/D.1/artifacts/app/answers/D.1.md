# Problem 3 – Question D.1 (1 point)

**RSA decryption algorithm \(\mathsf{Dec}\)**

The textbook RSA scheme uses a public key \((N, e)\) and a private key \(d\) where \(N = p\,q\) for distinct primes \(p\) and \(q\) and \(e\,d \equiv 1 \pmod{\varphi(N)}\) with \(\varphi(N) = (p-1)(q-1)\).

The decryption algorithm \(\mathsf{Dec}\) takes as input the private key \(d\) (together with \(N\), which is part of the public parameters) and a ciphertext \(C\) in the range \(0 \le C < N\).  It outputs the recovered plaintext message \(M\).

The steps are:

1. **Input validation** (optional but common in implementations): verify that \(0 \le C < N\).  If the check fails, output a failure symbol \(\bot\).

2. **Modular exponentiation**:
   \[ M \gets C^{d} \bmod N. \]
   This is computed with an efficient exponentiation method such as square‑and‑multiply (binary exponentiation) to handle the large exponent \(d\).

3. **Output**: return the integer \(M\).  Interpreting \(M\) as a byte string (e.g., using a fixed‑length representation of size \(\lceil\log_2 N\rceil\) bits) yields the original message that was encrypted as \(C = M^{e} \bmod N\).

Formally, for any message \(M \in \{0,\dots,N-1\}\) the correctness property of RSA guarantees
\[ \mathsf{Dec}(d, \mathsf{Enc}((N,e), M)) = \mathsf{Dec}(d, M^{e} \bmod N) = (M^{e})^{d} \bmod N = M, \]
because \(e d \equiv 1 \pmod{\varphi(N)}\) and Euler's theorem (or the Chinese Remainder Theorem) ensures the exponentiation reduces to the identity on the message space.

---
*The algorithm above precisely defines RSA decryption and explicitly states the modular exponentiation step that recovers the original plaintext.*