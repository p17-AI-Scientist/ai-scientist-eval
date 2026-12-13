# Problem D.1 – RSA Decryption Algorithm

**Decryption algorithm \(\textsf{Dec}\) for the textbook RSA scheme**

Given:
- The public key \((N, e)\) where \(N = p q\) with distinct primes \(p, q\).
- The private key \(d\) satisfying \(e d \equiv 1 \pmod{\varphi(N)}\), where \(\varphi(N) = (p-1)(q-1)\).
- A ciphertext \(C \in \{0,1,\dots, N-1\}\) produced as \(C = M^{e} \bmod N\).

The decryption algorithm proceeds as follows:

1. **Input** – Receive the ciphertext \(C\) and the secret key \(d\).
2. **Modular exponentiation** – Compute the plaintext integer
   \[ M \gets C^{d} \bmod N. \]
   This exponentiation is performed using an efficient algorithm such as square‑and‑multiply (binary exponentiation) to keep the computation polynomial in \(\log N\).
3. **Output** – Return the integer \(M\).  If the original message was encoded as a bit‑string, a deterministic encoding/decoding routine (e.g., big‑endian conversion) is applied to obtain the original bit‑string.

**Correctness argument** (brief, for completeness):
Because \(e d \equiv 1 \pmod{\varphi(N)}\), there exists an integer \(k\) such that \(e d = 1 + k\varphi(N)\).  For any \(M\) with \(\gcd(M,N)=1\) (which holds for all valid RSA messages after appropriate padding), Euler's theorem gives
\[ M^{\varphi(N)} \equiv 1 \pmod N. \]
Therefore
\[ M^{e d} = M^{1 + k\varphi(N)} = M \cdot \big(M^{\varphi(N)}\big)^{k} \equiv M \pmod N, \]
so the computed \(M\) equals the original plaintext.

If the message space includes values not coprime to \(N\) (e.g., 0), the Chinese Remainder Theorem can be used to show the same result; textbook RSA usually restricts to \(M \in \mathbb{Z}_N^{*}\) for this reason.

---
**Thus,** the RSA decryption algorithm simply raises the ciphertext to the secret exponent \(d\) modulo the RSA modulus \(N\) and returns the resulting integer as the recovered message.
