# Problem 3 – Applied Cryptography

## Question A (4 points)

**Public‑key encryption (PKE) scheme.**

A public‑key encryption scheme is defined by a triple of probabilistic polynomial‑time algorithms \((\mathsf{KGen}, \mathsf{Enc}, \mathsf{Dec})\):

1. **Key‑generation \(\mathsf{KGen}\).**
   - Input: a security parameter \(\lambda\) (usually the length of the RSA modulus). 
   - Output: a pair \((\mathsf{pk}, \mathsf{sk})\) where \(\mathsf{pk}\) is the *public key* that may be published and \(\mathsf{sk}\) is the *secret (private) key* that must be kept confidential.  
   - For RSA, \(\mathsf{pk}= (N,e)\) with \(N=pq\) a product of two large primes and \(e\) a public exponent, while \(\mathsf{sk}= (N,d)\) with \(d\) satisfying \(ed \equiv 1 \pmod{\varphi(N)}\).

2. **Encryption \(\mathsf{Enc}\).**
   - Input: the public key \(\mathsf{pk}\) and a message \(m\) from the message space \(\mathcal{M}\) (for RSA typically an integer \(0\le m<N\)).
   - Output: a ciphertext \(c\) computed as a (probabilistic) function of \(\mathsf{pk}\) and \(m\).  
   - In textbook RSA the deterministic function is \(c = m^{e}\bmod N\); in practice a random padding scheme such as OAEP is added, making \(\mathsf{Enc}\) probabilistic.

3. **Decryption \(\mathsf{Dec}\).**
   - Input: the secret key \(\mathsf{sk}\) and a ciphertext \(c\).
   - Output: the recovered message \(m'\) (or a special failure symbol).  
   - For RSA, \(m' = c^{d}\bmod N\) (or the OAEP un‑padding algorithm after modular exponentiation).

---

### Correctness of a PKE scheme

A PKE scheme is *correct* if decryption inverts encryption for every admissible message when the key pair is generated honestly. Formally, letting \((\mathsf{pk},\mathsf{sk}) \gets \mathsf{KGen}(\lambda)\) and \(m\in\mathcal{M}\), the following holds with probability 1 (or overwhelming probability if the scheme is randomized):

\[
\Pr\big[\mathsf{Dec}_{\mathsf{sk}}(\mathsf{Enc}_{\mathsf{pk}}(m)) = m\big] = 1.
\]

The probability is taken over the randomness of \(\mathsf{KGen}\) and \(\mathsf{Enc}\). In RSA with deterministic exponentiation the equality is exact; with probabilistic padding schemes the decryption algorithm must first remove the randomness and then return the original plaintext, and the probability of a decryption error must be negligible.

Correctness guarantees that an honest receiver possessing the private key can always recover the sender’s original message, which is a prerequisite for any meaningful security definition (e.g., IND‑CPA). Without correctness, the scheme would be unusable even if it were cryptographically hard to break.
