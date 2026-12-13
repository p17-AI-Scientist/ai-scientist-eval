# Problem 3 – Question A

**Public‑key encryption (PKE) scheme**

A public‑key encryption scheme is a triple of probabilistic polynomial‑time algorithms

$$\mathsf{KGen},\;\mathsf{Enc},\;\mathsf{Dec}.$$ 

Each algorithm has a precise role:

1. **Key‑generation (\(\mathsf{KGen}\))**
   - Input: a security parameter \(\lambda\) (often implicit, e.g. the length of the RSA modulus).
   - Output: a pair of keys \((\mathsf{pk},\mathsf{sk})\).
   - \(\mathsf{pk}\) is the *public key* that may be distributed to anyone; \(\mathsf{sk}\) is the *private (secret) key* that must be kept confidential by the holder.
   - In RSA, \(\mathsf{pk}= (N,e)\) where \(N=pq\) is a product of two large primes and \(e\) is the public exponent, while \(\mathsf{sk}= (N,d)\) with \(d\) the private exponent satisfying \(ed \equiv 1\pmod{\phi(N)}\).

2. **Encryption (\(\mathsf{Enc}\))**
   - Input: a public key \(\mathsf{pk}\) and a plaintext message \(m\) taken from the message space \(\mathcal{M}\).  In most definitions the algorithm is probabilistic: it also uses fresh randomness \(r\).
   - Output: a ciphertext \(c\) belonging to the ciphertext space \(\mathcal{C}\).
   - For RSA the textbook encryption computes \(c = m^{e}\bmod N\).  A randomized RSA‑OAEP encryption would first encode \(m\) with a padding scheme that incorporates randomness, then raise the result to the power \(e\) modulo \(N\).

3. **Decryption (\(\mathsf{Dec}\))**
   - Input: a secret key \(\mathsf{sk}\) and a ciphertext \(c\in\mathcal{C}\).
   - Output: a plaintext \(m'\) (or a special failure symbol \(\bot\) if the ciphertext is malformed).
   - In RSA the deterministic decryption computes \(m' = c^{d}\bmod N\).  With padded schemes the algorithm first removes the padding and checks its integrity before returning the recovered message.

---

### Correctness of a PKE scheme

Correctness states that *honest* encryption followed by decryption recovers the original plaintext with overwhelming probability. Formally, for all security parameters \(\lambda\) and for every message \(m\) in the allowed message space \(\mathcal{M}_\lambda\):

$$\Pr\big[\mathsf{Dec}(\mathsf{sk},\;\mathsf{Enc}(\mathsf{pk}, m; r)) = m\big] \;=\; 1 - \text{negl}(\lambda),$$

where the probability is taken over the random choices of the key‑generation algorithm, the encryption randomness \(r\), and any internal randomness of the decryption algorithm. The term \(\text{negl}(\lambda)\) denotes a negligible function in the security parameter, i.e., a function that grows slower than the inverse of any polynomial.

Intuitively, correctness guarantees that a correctly generated key pair works as intended: anyone who encrypts with the public key can be sure that the holder of the matching secret key will obtain the exact original message (up to an insignificant failure probability). In RSA, correctness follows from Euler’s theorem: if \(ed \equiv 1 \pmod{\phi(N)}\) then for any \(m\) coprime to \(N\), \((m^{e})^{d} \equiv m \pmod{N}\).

---

**Summary**
- \(\mathsf{KGen}\) creates a public/secret key pair.
- \(\mathsf{Enc}\) uses the public key (and randomness) to transform a plaintext into a ciphertext.
- \(\mathsf{Dec}\) uses the secret key to recover the plaintext from the ciphertext.
- *Correctness* asserts that for every valid message, decryption of an honestly generated ciphertext yields the original message except with negligible probability.
