# Answer to Problem E

## Overview
The protocol uses **textbook RSA** to transport a random 1024‑bit value \(R\) and then derives the 256‑bit session key
\[K = \text{SHA‑256}(R'_{\text{LSB}_{1024}})\]
where \(R'\) is the integer obtained after RSA decryption and the subscript denotes the *least‑significant 1024 bits* of \(R'\).
Because textbook RSA is **multiplicative**,
\[\mathsf{Dec}_{d}(C_1\cdot C_2 \bmod N) = \mathsf{Dec}_{d}(C_1) \cdot \mathsf{Dec}_{d}(C_2) \bmod N.\]
The attacker can therefore influence the value that the server truncates by sending specially crafted ciphertexts of the form
\[C^{*}_{t}= 2^{e t}\, C^{*}\;\bmod N\]
for a chosen integer \(t\).  The following attack recovers the session key \(K\) for *any* session with essentially one network round‑trip.

---
## Attack description

1. **Eavesdrop / intercept** the legitimate ciphertext \(C^{*}=R^{e}\bmod N\) that the client sends.
2. **Choose** an integer \(t\) such that
   \[2^{t} \cdot R < N.\]
   Since \(R < 2^{1024}\) and the RSA modulus is \(N\) with \(\lvert N \rvert =3072\) bits, any \(t\) with
   \[0 \le t \le 3072-1024 = 2048\]
   satisfies the inequality for *all* possible \(R\).  A convenient choice is the maximum
   \(t = 2048\).
3. **Compute** the modified ciphertext
   \[C^{*}_{t}= \bigl(2^{e t} \bmod N\bigr)\;\cdot C^{*}\;\bmod N.\]
   The exponentiation \(2^{e t}\bmod N\) is easy: it is a modular exponentiation with public exponent \(e=2^{16}+1\) and can be performed in negligible time with Python's ``pow``.
4. **Send** \(C^{*}_{t}\) to the server *instead* of the original \(C^{*}\).
5. The server decrypts:
   \[R' = \bigl(C^{*}_{t}\bigr)^{d} \bmod N
        = \bigl(2^{e t} C^{*}\bigr)^{d} \bmod N
        = 2^{t}\, \underbrace{(C^{*})^{d}}_{=R}\bmod N.
   Because of the choice of \(t\) we have \(2^{t}R < N\), so the modular reduction does **nothing** and
   \[R' = 2^{t} R.\]
6. The server now truncates the *least‑significant 1024 bits* of \(R'\).  A left‑shift by \(t\ge 1024\) inserts \(t\) zero bits at the right‑hand side, i.e. the low 1024 bits of \(R'\) are **all zero**.
7. Consequently the derived session key is
   \[K = \text{SHA‑256}(0^{1024}) = \text{SHA‑256}(\text{1024 zero bits}).\]
   The attacker knows this value because the hash of a known constant is public.  Hence the attacker now knows the exact session key \(K\) that the server will use for the rest of the protocol.

---
## Why the attack works

* **Multiplicative property** – Textbook RSA satisfies \(\mathsf{Dec}(C_1 C_2) = \mathsf{Dec}(C_1)\,\mathsf{Dec}(C_2)\).  By multiplying the intercepted ciphertext with a *known* RSA encryption of a power of two, the attacker forces the decrypted value to be a known scalar multiple of the original secret \(R\).
* **Size gap** – The RSA modulus is 3072 bits while the random value \(R\) occupies only 1024 bits.  This leaves a 2048‑bit “headroom’’ that can be filled with zeros by left‑shifting \(R\) without causing a wrap‑around modulo \(N\).
* **Server truncation** – The protocol discards the *high* part of the decrypted integer and keeps only the *low* 1024 bits.  By shifting \(R\) left far enough, the low part becomes a deterministic all‑zero string, nullifying the randomness of \(R\).
* **Hashing does not help** – Even though SHA‑256 is collision‑resistant, the attacker does not need to find a collision; they force the input to the hash to be a known constant, making the output (the session key) completely predictable.

---
## Practicality and efficiency
* **Computational effort** – Computing \(2^{e t}\bmod N\) is a single modular exponentiation with a public exponent; using Python’s built‑in ``pow(base, exp, mod)`` it takes a few milliseconds even for a 3072‑bit modulus.
* **Network interaction** – Only one modified ciphertext needs to be sent to the server; the server’s normal response (the AE‑encrypted confirmation message) is irrelevant for key recovery.
* **No factorisation or key extraction** – The attack never attempts to factor \(N\) or recover the private exponent \(d\); it exploits the protocol‑level design flaw.
* **Universality** – The same attack works for *any* session because the size relationship (1024‑bit random value, 3072‑bit modulus) and the truncation rule are fixed.

Thus the attack runs in polynomial time, requires negligible resources, and succeeds with probability 1.

---
## Conclusion
The developer’s claim of security is false.  The protocol’s use of textbook RSA together with a deterministic truncation of the decrypted integer creates a multiplicative‑shift vulnerability.  By sending the ciphertext
\[C^{*}_{t}=2^{e t} C^{*}\bmod N\]
with \(t\ge 2048\), the attacker forces the server to derive a session key equal to the publicly known hash of an all‑zero 1024‑bit string, thereby learning the exact key \(K\) without breaking RSA or the hash function.  The attack is trivial to implement, runs in essentially constant time, and completely compromises the confidentiality of the session.   
