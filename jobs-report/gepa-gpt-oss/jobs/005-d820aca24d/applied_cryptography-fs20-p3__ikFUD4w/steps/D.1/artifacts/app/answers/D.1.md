# Question D.1 – RSA Decryption Algorithm (Dec)

For the textbook RSA encryption scheme the public key is a modulus‑exponent pair \((N, e)\) with \(N = p q\) (where \(p,q\) are distinct primes) and the private key is the exponent \(d\) satisfying
\[
 e d \equiv 1 \pmod{\phi(N)} \quad\text{where }\phi(N) = (p-1)(q-1).
\]

The decryption algorithm \(\mathsf{Dec}\) takes as input the secret key \(d\) together with a ciphertext \(C \in \{0,\dots,N-1\}\) and outputs the plaintext integer \(M\).  It proceeds as follows:

1. **Input validation** (optional but common in implementations):
   - Verify that \(0 \le C < N\).  If the ciphertext lies outside this range, reject it (output a failure symbol \(\bot\)).

2. **Modular exponentiation**:
   - Compute the integer
     \[ M \gets C^{d} \bmod N. \]
   - The exponentiation is performed with a fast algorithm such as *square‑and‑multiply* (binary exponentiation) to run in time polynomial in \(\log N\).

3. **Output**:
   - Return the integer \(M\).  In the textbook scheme the plaintext is interpreted as the original message (e.g., a number encoding a bit‑string) directly from \(M\).

---

### Correctness sketch
Because \(e d \equiv 1 \pmod{\phi(N)}\), there exists an integer \(k\) such that \(e d = 1 + k\phi(N)\).  For any ciphertext \(C = M^{e} \bmod N\) with \(M\) coprime to \(N\), Euler’s theorem gives \(M^{\phi(N)} \equiv 1 \pmod N\).  Therefore
\[
 C^{d} \equiv (M^{e})^{d} \equiv M^{1 + k\phi(N)} \equiv M \cdot (M^{\phi(N)})^{k} \equiv M \pmod N.
\]
If \(M\) shares a factor with \(N\) (i.e., \(M\) is a multiple of \(p\) or \(q\)), the same equality holds trivially because both sides are zero modulo that prime.  Hence the algorithm always recovers the original plaintext.

---

**Summary**: \(\mathsf{Dec}(d, C) \) computes \(C^{d} \bmod N\) (after optional range checking) and returns the resulting integer as the decrypted message.