# Problem D – Question D.1 (1 point)

### RSA decryption algorithm `Dec`
For the textbook RSA scheme the ciphertext is
\[
C \equiv M^{\,e} \pmod N,
\]
where \(N = p\,q\) is the modulus, \(e\) is the public exponent and \(d\) is the private exponent satisfying \(e d \equiv 1 \pmod{\varphi(N)}\) with \(\varphi(N) = (p-1)(q-1)\).

The decryption algorithm \(Dec\) takes as input the secret key \(sk = (d, N)\) (the private exponent together with the modulus) and a ciphertext \(C \in \{0,\dots,N-1\}\) and outputs the original plaintext \(M\).

#### Steps of `Dec`
1. **Input**: secret key \((d, N)\) and ciphertext \(C\).
2. **Modular exponentiation**: compute
   \[
   M \;:=\; C^{\,d} \bmod N.
   \]
   This is performed with a fast exponentiation method (square‑and‑multiply) to run in polynomial time.
3. **Output**: return the integer \(M\).  Interpreting \(M\) as a bit‑string (or according to the encoding used by the encryption routine) yields the original message.

#### Correctness sketch
Since \(e d \equiv 1 \pmod{\varphi(N)}\), there exists an integer \(k\) such that \(e d = 1 + k\,\varphi(N)\).  For any message \(M\) with \(0 \le M < N\) we have
\[
M^{e d} \equiv M^{1 + k\varphi(N)} \equiv M \cdot \bigl(M^{\varphi(N)}\bigr)^{k} \equiv M \pmod N,
\]
where the last congruence follows from Euler’s theorem (or the Chinese Remainder Theorem for the case \(M\) divisible by \(p\) or \(q\)).  Hence the computed \(M\) equals the original plaintext, establishing the correctness of `Dec`.
