# Problem 3 – Question D.1

**RSA decryption algorithm \(\textsf{Dec}\)**

The RSA public‑key encryption scheme is defined by a public key \((N,e)\) and a private key \((N,d)\), where
* \(N = p q\) is the product of two distinct primes,
* \(e\) satisfies \(\gcd(e, \varphi(N)) = 1\) with \(\varphi(N) = (p-1)(q-1)\),
* \(d\) is the multiplicative inverse of \(e\) modulo \(\varphi(N)\):
  \[ e d \equiv 1 \pmod{\varphi(N)}. \]

Encryption of a message \(M\) (interpreted as an integer with \(0 \le M < N\)) is
\[ C \;=\; M^{e} \bmod N. \]

Decryption uses the private exponent \(d\) to recover \(M\) from a ciphertext \(C\).

---
### Decryption algorithm \(\textsf{Dec}\)
```
Input : private key (N,d), ciphertext C ∈ {0,…,N‑1}
Output: plaintext M ∈ {0,…,N‑1}

1. Compute M ← C^d mod N               // modular exponentiation
2. Return M
```
The modular exponentiation in step 1 is performed with a fast algorithm such as square‑and‑multiply (or, in practice, the Chinese Remainder Theorem (CRT) optimization: compute
  M_p = C^{d mod (p‑1)} mod p,
  M_q = C^{d mod (q‑1)} mod q,
  then combine M_p and M_q using the CRT to obtain M mod N).
The CRT version is mathematically equivalent and yields the same result while being roughly four times faster.

---
### Correctness argument
Because \(e d \equiv 1 \pmod{\varphi(N)}\), there exists an integer \(k\) such that \(e d = 1 + k\varphi(N)\).  For any \(M\) with \(0 \le M < N\) we have
\[
M^{e d} = M^{1 + k\varphi(N)} = M \cdot (M^{\varphi(N)})^{k}.\
\]
Euler's theorem states that \(M^{\varphi(N)} \equiv 1 \pmod N\) whenever \(\gcd(M,N)=1\).  If \(M\) is a multiple of \(p\) or \(q\) the congruence still holds individually modulo each prime, and by the Chinese Remainder Theorem the equality holds modulo \(N\).  Hence
\[
M^{e d} \equiv M \pmod N.
\]
Since the ciphertext is \(C = M^{e} \bmod N\), raising \(C\) to the power \(d\) yields
\[
C^{d} \equiv (M^{e})^{d} \equiv M^{e d} \equiv M \pmod N,
\]
which is exactly the value returned by step 1.  Therefore the algorithm correctly recovers the original plaintext.

---
*The description above follows the standard textbook definition of RSA decryption and includes the essential mathematical justification for its correctness.*