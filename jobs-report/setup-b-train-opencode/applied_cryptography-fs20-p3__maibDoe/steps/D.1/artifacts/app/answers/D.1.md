# Problem D – Question 1

**RSA decryption algorithm (Dec)**

For the textbook RSA scheme the secret key is the private exponent \(d\) together with the modulus \(N = pq\).  The decryption algorithm \(\mathsf{Dec}\) takes as input the secret key \((N,d)\) and a ciphertext \(C\) (an integer in \([0, N-1]\)) and outputs the plaintext message \(M\).

---

### Plain‑text computation
The core mathematical step is modular exponentiation with the private exponent:

$$
M \;=\; C^{\,d} \bmod N.
$$
Because \(ed \equiv 1 \pmod{\varphi(N)}\) where \(\varphi(N) = (p-1)(q-1)\), Euler’s theorem (or the Chinese Remainder Theorem) guarantees that for any valid ciphertext \(C = M^e \bmod N\) we have

$$
(C^{d}) \equiv (M^{e})^{d} \equiv M^{ed} \equiv M^{1 + k\varphi(N)} \equiv M \pmod N.
$$
Thus the exponentiation recovers the original message.

---

### Practical implementation (CRT optimisation)
In practice the decryption is performed with the Chinese Remainder Theorem to speed up the exponentiation:
1. Compute the reduced exponents \(d_p = d \bmod (p-1)\) and \(d_q = d \bmod (q-1)\).
2. Compute the two partial decryptions
   $$
   m_p = C^{d_p} \bmod p,
   \qquad
   m_q = C^{d_q} \bmod q.
   $$
3. Compute the coefficient \(q^{-1} \bmod p\) (the modular inverse of \(q\) modulo \(p\)).
4. Combine the two residues using CRT:
   $$
   M = m_q + q \cdot \bigl((m_p - m_q) \cdot q^{-1} \bmod p\bigr).
   $$
The result satisfies \(0 \le M < N\) and equals the plaintext.

---

### Error handling (optional)
A textbook implementation may optionally check that the ciphertext lies in the correct range \(0 \le C < N\) and that the resulting message is a valid encoding (e.g., proper padding).  If a check fails the algorithm returns a special symbol \(\bot\) to indicate an invalid ciphertext.

---

### Summary of the algorithm
```
Dec((N,d), C):
    if C < 0 or C ≥ N: return ⊥
    // (optional) CRT optimisation
    compute p, q from the secret key (or store them separately)
    d_p ← d mod (p‑1)
    d_q ← d mod (q‑1)
    m_p ← C^{d_p} mod p
    m_q ← C^{d_q} mod q
    inv_q ← q^{‑1} mod p
    M   ← m_q + q·((m_p‑m_q)·inv_q mod p)
    return M
```
The essential mathematical operation is the modular exponentiation \(C^{d} \bmod N\), which, by the RSA key relation, exactly inverts the encryption step \(M^{e} \bmod N\).