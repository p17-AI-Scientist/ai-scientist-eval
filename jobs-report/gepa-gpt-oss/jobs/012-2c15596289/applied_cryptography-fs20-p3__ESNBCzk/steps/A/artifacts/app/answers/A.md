# Problem 3 – Question A

**Public‑key encryption (PKE) scheme**

A public‑key encryption scheme is defined by three polynomial‑time algorithms

1. **Key Generation – `KGen`**
   *Input:* a security parameter \(\lambda\) (usually the length of the modulus in bits). 
   *Output:* a pair \((\mathsf{pk}, \mathsf{sk})\) where
   - \(\mathsf{pk}\) is the *public key* that may be distributed to anyone, and
   - \(\mathsf{sk}\) is the *secret (private) key* that must be kept confidential by the owner.
   
   In RSA, for example, `KGen` chooses two large primes \(p,q\), computes \(N = pq\) and \(\phi(N) = (p-1)(q-1)\), selects an encryption exponent \(e\) coprime to \(\phi(N)\), and then computes the decryption exponent \(d\) such that \(ed \equiv 1 \pmod{\phi(N)}\).  The public key is \((N,e)\) and the secret key is \(d\) (together with \(p,q\) if needed).

2. **Encryption – `Enc`**
   *Input:* the public key \(\mathsf{pk}\) and a plaintext message \(m\) taken from the allowed message space \(\mathcal{M}\).
   *Output:* a ciphertext \(c \in \mathcal{C}\).
   
   The algorithm is publicly known; anyone possessing \(\mathsf{pk}\) can compute the ciphertext.  In RSA, encryption is performed as
   \[ c = m^{e} \bmod N. \]
   The randomness (if the scheme is probabilistic) is incorporated inside `Enc` (e.g., padding, random masks).

3. **Decryption – `Dec`**
   *Input:* the secret key \(\mathsf{sk}\) and a ciphertext \(c\).
   *Output:* a plaintext \(m'\) (or a distinguished failure symbol \(\perp\) if the ciphertext is malformed).
   
   Using the RSA example, decryption computes
   \[ m' = c^{d} \bmod N. \]
   The algorithm runs in polynomial time for the legitimate holder of \(\mathsf{sk}\) and should recover the original message.

---

### Correctness of a PKE scheme

A PKE scheme is **correct** if, for every security parameter \(\lambda\) and for every message \(m\) in the message space \(\mathcal{M}\), the following holds with overwhelming probability (i.e., probability 1‑negl(\(\lambda\))):

\[\Pr\big[\text{Dec}(\text{sk},\;\text{Enc}(\text{pk}, m)) = m\big] = 1.
\]

Formally, let \((\text{pk},\text{sk}) \leftarrow \text{KGen}(1^{\lambda})\).  Then for all \(m \in \mathcal{M}\) we require

\[ \text{Dec}(\text{sk}, \; \text{Enc}(\text{pk}, m)) = m. \]

If the encryption algorithm is randomized, the probability is taken over the internal randomness of `Enc` (and any randomness used by `KGen`).  The definition guarantees that an honest user who encrypts a message with the public key and later decrypts it with the matching secret key always obtains the original plaintext, except with a negligible chance of error.

---

**Summary**
- `KGen` creates a public/secret key pair.
- `Enc` transforms a plaintext into a ciphertext using the public key.
- `Dec` recovers the plaintext from the ciphertext using the secret key.
- *Correctness* means that decrypting a correctly generated ciphertext always yields the original plaintext (up to negligible probability), ensuring the scheme works as intended.
