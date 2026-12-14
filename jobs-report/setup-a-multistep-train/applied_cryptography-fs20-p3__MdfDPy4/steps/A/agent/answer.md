# Problem 3 – Question A  

### Public‑Key Encryption (PKE) Scheme  

A public‑key encryption scheme is a triple of probabilistic polynomial‑time algorithms  

\[
\mathsf{KGen},\qquad \mathsf{Enc},\qquad \mathsf{Dec}.
\]

---

#### 1.  \(\mathsf{KGen}\)  – Key Generation  

*Input:* a security parameter \(1^{\lambda}\) (e.g. the bit‑length of the RSA modulus).  

*Output:* a pair of keys \((\mathsf{pk},\mathsf{sk})\).  

- \(\mathsf{pk}\) is the **public encryption key** that may be published and given to any sender.  
- \(\mathsf{sk}\) is the **private decryption key** that is kept secret by the intended receiver.  

The algorithm is required to be efficiently computable (running in time polynomial in \(\lambda\)) and to produce keys that satisfy the structural constraints of the underlying hard problem (e.g. for RSA, \(\mathsf{pk}=(N,e)\) with \(N=pq\) a product of two safe primes, and \(\mathsf{sk}=d\) such that \(ed\equiv 1\pmod{\varphi(N)}\)).  

---

#### 2.  \(\mathsf{Enc}\) – Encryption  

*Input:* a public key \(\mathsf{pk}\) and a message \(m\) drawn from the message space \(\mathcal{M}\).  

*Output:* a ciphertext \(c\in\mathcal{C}\).  

Formally, \(\mathsf{Enc}_{\mathsf{pk}}(m;r)\) may be randomized, where \(r\) denotes the internal randomness. The randomness guarantees *semantic security*: the same plaintext encrypted twice (with the same \(\mathsf{pk}\)) yields (with overwhelming probability) two unrelated ciphertexts.  

For RSA‑OAEP, for instance, \(\mathsf{Enc}_{(N,e)}(m;r)=\text{OAEPEncode}(m;r)^{\,e}\bmod N\).  

---

#### 3.  \(\mathsf{Dec}\) – Decryption  

*Input:* a private key \(\mathsf{sk}\) and a ciphertext \(c\).  

*Output:* the original message \(m\) (or a special failure symbol \(\bot\) if \(c\) is malformed).  

The algorithm must be deterministic and efficiently computable. For RSA, \(\mathsf{Dec}_{d}(c)=c^{\,d}\bmod N\) followed by the OAEP decoding step.  

---

### Correctness of a PKE Scheme  

Correctness is the functional guarantee that encryption followed by decryption reproduces the original plaintext (except with negligible probability due to the inherent randomness of encryption). Formally, a PKE scheme \((\mathsf{KGen},\mathsf{Enc},\mathsf{Dec})\) is *correct* if  

\[
\Pr\big[\,\mathsf{Dec}_{\mathsf{sk}}(\mathsf{Enc}_{\mathsf{pk}}(m)) = m \,\big] \ge 1-\text{negl}(\lambda)
\]

for every security parameter \(\lambda\), for every key pair \((\mathsf{pk},\mathsf{sk})\) output by \(\mathsf{KGen}(1^{\lambda})\), and for every message \(m\in\mathcal{M}\).  

The probability is taken over the randomness used by \(\mathsf{KGen}\) and \(\mathsf{Enc}\) (and possibly any internal randomness of \(\mathsf{Dec}\) if it is not deterministic). The term \(\text{negl}(\lambda)\) denotes a *negligible* function in \(\lambda\), i.e., a function that grows slower than the inverse of any polynomial.  

In words: **with overwhelming probability a ciphertext produced by the encryption algorithm under the public key can be recovered exactly by the decryption algorithm using the matching private key.**  

Correctness is a necessary prerequisite for any usable encryption scheme; without it, legitimate receivers would be unable to obtain the intended messages even in the honest‑but‑curious setting.  

---  

**Summary**  

- \(\mathsf{KGen}\) creates a correlated public/private key pair.  
- \(\mathsf{Enc}\) (using the public key) maps a plaintext to a ciphertext, typically using randomness.  
- \(\mathsf{Dec}\) (using the private key) reverses this mapping, outputting the original plaintext.  
- *Correctness* demands that for every correctly generated key pair and every plaintext, decryption of an encryption yields the original plaintext except with negligible probability.
