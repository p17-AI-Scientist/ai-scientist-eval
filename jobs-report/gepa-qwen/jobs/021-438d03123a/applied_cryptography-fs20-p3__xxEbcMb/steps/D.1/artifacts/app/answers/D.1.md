# Problem 3, Question D.1 — RSA Decryption Algorithm

## Algorithm: \(\text{Dec}_{(N,\,d)}(C)\)

**Input:**
- Private key \((N, d)\), where \(N = pq\) for primes \(p, q\) and \(d \equiv e^{-1} \pmod{\varphi(N)}\).
- A ciphertext \(C \in \{0, 1, \ldots, N-1\}\).

**Computation:**
\[
M \;=\; C^{\,d} \bmod N.
\]

**Output:** The plaintext message \(M \in \{0, 1, \ldots, N-1\}\).

---

In words: to decrypt a ciphertext \(C\), raise it to the power \(d\) modulo \(N\). This reverses the encryption operation \(C = M^e \bmod N\), because by construction \(d \cdot e \equiv 1 \pmod{\varphi(N)}\), which ensures that \(C^d \equiv M^{ed} \equiv M \pmod{N}\) for all \(M \in \{0, \ldots, N-1\}\).
