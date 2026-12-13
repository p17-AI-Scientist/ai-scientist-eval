# Problem 3 – Question A

**Public‑key encryption (PKE) scheme** – triple \((\mathsf{KGen},\mathsf{Enc},\mathsf{Dec})\)

---

### 1. \(\mathsf{KGen}\) – Key‑generation algorithm

- **Input:** A security parameter \(\lambda\) (e.g., the length of the RSA modulus).  
- **Output:** A *public key* \(\mathsf{pk}\) and a *secret (private) key* \(\mathsf{sk}\).
- **Behaviour (RSA instance):**
  1. Choose two distinct large primes \(p,q\) of roughly \(\lambda/2\) bits.
  2. Compute the modulus \(N = p q\).
  3. Compute \(\phi(N) = (p-1)(q-1)\).
  4. Choose an integer \(e\) such that \(1 < e < \phi(N)\) and \(\gcd(e,\phi(N)) = 1\) (the public exponent).
  5. Compute the *private* exponent \(d\) as the modular inverse of \(e\) modulo \(\phi(N)\), i.e. \(d e \equiv 1 \pmod{\phi(N)}\).
  6. Output \(\mathsf{pk}= (N,e)\) and \(\mathsf{sk}= (N,d)\).

The algorithm is *probabilistic* (step 1 involves random prime generation) and must be efficiently computable.

---

### 2. \(\mathsf{Enc}\) – Encryption algorithm

- **Input:** Public key \(\mathsf{pk}\) and a plaintext message \(m\) taken from the message space \(\mathcal{M}\).
- **Output:** A ciphertext \(c\) belonging to the ciphertext space \(\mathcal{C}\).
- **Behaviour (RSA instance):**
  1. Represent the message as an integer \(m\) with \(0 \le m < N\) (often by padding, e.g., OAEP).
  2. Compute the ciphertext
     \[\displaystyle c \equiv m^{e}\;\bmod N.\]
  3. Return \(c\).

The algorithm may be randomized when a padding scheme is used; the randomness ensures semantic security.

---

### 3. \(\mathsf{Dec}\) – Decryption algorithm

- **Input:** Secret key \(\mathsf{sk}\) and a ciphertext \(c\).
- **Output:** The recovered plaintext \(m\).
- **Behaviour (RSA instance):**
  1. Compute
     \[\displaystyle m \equiv c^{d}\;\bmod N.\]
  2. Return \(m\) (or, after removing the padding, the original message).

The computation uses the private exponent \(d\) that was derived in \(\mathsf{KGen}\).

---

### 4. Correctness of a PKE scheme

A public‑key encryption scheme is **correct** if decryption always recovers the original plaintext when the ciphertext was produced by the corresponding encryption algorithm with the matching keys. Formally, for every security parameter \(\lambda\), for every key pair \((\mathsf{pk},\mathsf{sk}) \leftarrow \mathsf{KGen}(1^{\lambda})\), and for every message \(m\in \mathcal{M}\),

\[\Pr\big[\mathsf{Dec}(\mathsf{sk},\;\mathsf{Enc}(\mathsf{pk},m)) = m\big] = 1.\]

The probability is taken over any randomness used by \(\mathsf{KGen}\) and \(\mathsf{Enc}\). In the RSA example, correctness follows from Euler’s theorem (or the Chinese Remainder Theorem): because \(d e \equiv 1 \pmod{\phi(N)}\), for any \(m\) coprime to \(N\) we have

\[m^{ed} \equiv m^{1+ k\phi(N)} \equiv m \;(\bmod N).
\]
If a padding scheme is used, the padding is designed so that the above equality still holds after removing the padding.

Thus, correctness guarantees that a legitimate receiver who possesses the secret key can always obtain the exact original message from a ciphertext generated with the associated public key.

---

*End of answer.*