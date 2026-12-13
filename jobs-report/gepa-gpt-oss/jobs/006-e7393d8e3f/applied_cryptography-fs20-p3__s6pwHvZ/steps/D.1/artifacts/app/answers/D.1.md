# Problem D – Question 1

**RSA decryption algorithm (\(\mathsf{Dec}\))**

---

### Input
- Ciphertext \(C\) with \(0 \le C < N\).
- Private key \(d\) (and implicitly the modulus \(N = p q\)).

### Output
- Plaintext \(M\) such that \(M = C^{d} \bmod N\) and \(0 \le M < N\).

---

### Algorithm \(\mathsf{Dec}(d, C)\)
1. **Modular exponentiation**
   \[ M \gets C^{d} \bmod N. \]
   This can be computed with the square‑and‑multiply method in time \(O(\log d)\).
2. **(Optional) CRT optimisation** – For efficiency one may:
   * Compute \(d_p = d \bmod (p-1)\) and \(d_q = d \bmod (q-1)\).
   * Compute \(M_p = C^{d_p} \bmod p\) and \(M_q = C^{d_q} \bmod q\).
   * Recombine using the Chinese Remainder Theorem:
     \[ M = \bigl( M_q + q \cdot ((M_p - M_q) \cdot q^{-1} \bmod p) \bigr) \bmod N. \]
   The CRT version yields the same result as step 1 but is faster in practice.
3. **Return** \(M\).

---

### Correctness justification
Because the keys satisfy \(e d \equiv 1 \pmod{\varphi(N)}\) where \(\varphi(N) = (p-1)(q-1)\), there exists an integer \(k\) such that \(e d = 1 + k \varphi(N)\).  For any message \(M\) with \(0 \le M < N\) we have
\[
C = M^{e} \pmod N \quad\Longrightarrow\quad C^{d} = (M^{e})^{d} = M^{e d} = M^{1 + k\varphi(N)}.
\]
If \(\gcd(M,N)=1\), Euler's theorem gives \(M^{\varphi(N)} \equiv 1 \pmod N\), hence \(C^{d} \equiv M \pmod N\).  If \(M\) shares a factor with \(N\) (i.e., is a multiple of \(p\) or \(q\)), the equality also holds because the exponentiation reduces correctly modulo each prime and the CRT reconstruction yields the unique number in \([0,N)\).  Therefore the algorithm always recovers the original plaintext.

---

*End of answer.*