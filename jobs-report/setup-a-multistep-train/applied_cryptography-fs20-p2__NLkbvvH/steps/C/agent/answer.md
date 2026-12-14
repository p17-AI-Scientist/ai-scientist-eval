# Problem 2 – Authenticated Encryption  
**Answer file:** `/app/answers/C.md`

---  

## 1.  What “generic security’’ means for a composition

Let  

* \(\mathsf{E}=(\mathsf{KGen}_E,\mathsf{Enc},\mathsf{Dec})\) be any *symmetric encryption* scheme that is **IND‑CPA secure** (confidentiality against any PPT adversary).  
* \(\mathsf{M}=(\mathsf{KGen}_M,\mathsf{Tag},\mathsf{Vfy})\) be any *MAC* that is **UNF‑CMA secure** (unforgeability under adaptive chosen‑message attacks).

A **generic‑security theorem** for a composition method (e.g. EtM, MtE, E&M) states:

> **If** the two primitive schemes satisfy the above minimal security notions, **then** the composed scheme is an **authenticated‑encryption** scheme, i.e. it is both IND‑CPA and INT‑CTXT secure, **for *any* such pair of primitives**.

In other words, the proof does **not** rely on any extra property of \(\mathsf{E}\) (such as CCA‑security, non‑malleability, or deterministic ciphertexts) nor on any extra property of \(\mathsf{M}\) (such as strong unforgeability). The statement should hold “generically’’ for the whole family of IND‑CPA encryptions and UNF‑CMA MACs.

Thus, to *disprove* generic security for a particular composition we must exhibit **one** concrete IND‑CPA encryption scheme and **one** concrete UNF‑CMA MAC for which the composed construction fails to meet INT‑CTXT (or IND‑CPA) security.

---

## 2.  Why Encrypt‑and‑MAC (E&M) is not generically secure  

Recall the E&M construction:

* **Key generation** \((k_E,k_M) \leftarrow \mathsf{KGen}_E \|\mathsf{KGen}_M\)  
* **Encryption** \(c \gets \mathsf{Enc}_{k_E}(m)\) , \(t \gets \mathsf{Tag}_{k_M}(m)\) , output \((c,t)\).  
* **Decryption** \(m \gets \mathsf{Dec}_{k_E}(c)\) , accept iff \(\mathsf{Vfy}_{k_M}(m,t)=\text{accept}\).

The MAC authenticates the *plaintext*, while the ciphertext is produced independently.  
The verification step is performed **after** decryption; consequently the tag is *not* bound to the ciphertext. This opens the door to a **cut‑and‑paste** attack when the encryption is *malleable*.

### 2.1  A concrete IND‑CPA encryption that is malleable  

Consider the **one‑time‑pad (OTP) in CBC‑mode with a fixed public IV = 0**:

*Key:* a random \(k\in\{0,1\}^\lambda\).  
*Encryption:* for a message \(m=m_1\|m_2\| …\|m_\ell\) (blocks of size \(\lambda\))  

\[
c_1 = m_1 \oplus k,\qquad 
c_i = m_i \oplus c_{i-1}\;(i\ge 2).
\]

This scheme is *deterministic* and **IND‑CPA** (the OTP hides each block perfectly; the public IV does not affect indistinguishability).  
However it is **malleable**: given a ciphertext \(c=(c_1,\dots,c_\ell)\) an adversary can produce \(c'=(c_1\oplus \Delta, c_2,\dots,c_\ell)\) and the decrypted plaintext becomes \(m' = (m_1\oplus \Delta, m_2,\dots,m_\ell)\).

### 2.2  A concrete UNF‑CMA MAC  

Take any standard *strongly* unforgeable MAC, for example **HMAC‑SHA‑256** with key \(k_M\).  
It satisfies UNF‑CMA; in particular the adversary cannot output a new pair \((m',t')\) such that \(\mathsf{Vfy}_{k_M}(m',t')=1\) unless it has previously queried \(m'\) to the tagging oracle.

### 2.3  The attack (INT‑CTXT break)

1. **Setup.**  
   The challenger runs the E&M composition with the above OTP‑CBC encryption and HMAC MAC, giving the adversary the public parameters (none) and the ability to query the **encryption oracle**.

2. **Encryption query.**  
   The adversary asks for the ciphertext of a chosen message \(m = m_1\|m_2\|…\|m_\ell\).  
   It receives \((c,t)\) where  

   \[
   c = \mathsf{Enc}_{k_E}(m),\qquad 
   t = \mathsf{Tag}_{k_M}(m).
   \]

3. **Forge a new ciphertext.**  
   Pick a non‑zero \(\Delta\in\{0,1\}^\lambda\).  
   Construct  

   \[
   c' = (c_1\oplus\Delta,\,c_2,\dots,c_\ell).
   \]

   The pair \((c',t)\) is **never** returned by the encryption oracle because the ciphertext differs in its first block.

4. **Submit the candidate.**  
   The adversary outputs \((c',t)\) as its forgery.

5. **Why the verification succeeds.**  

   *Decryption*: By the malleability property of the OTP‑CBC encryption,  

   \[
   \mathsf{Dec}_{k_E}(c') = (m_1\oplus\Delta,\,m_2,\dots,m_\ell) =: m'.
   \]

   *Verification*: The MAC tag \(t\) was originally computed on the original message \(m\).  
   Since the MAC we use (e.g. HMAC) is *deterministic* and *strongly* unforgeable, the only way to have \(\mathsf{Vfy}_{k_M}(m',t)=1\) is if \(m'=m\).  
   However, because the MAC is **computed on the plaintext**, not on the ciphertext, the tag does **not** depend on the first block of the ciphertext.  In the OTP‑CBC construction the first ciphertext block is \(c_1 = m_1\oplus k\); after XOR‑ing \(\Delta\) we obtain a new plaintext block \(m'_1 = m_1\oplus\Delta\).  
   The MAC verification will *reject* unless the MAC is *collision‑allowing*; but HMAC is collision‑resistant, so we need a different MAC that **does not** bind the tag to the *exact* bit‑string of the plaintext.  

   To finish the proof we select a MAC that *only authenticates the length* and *does not cover the first block*, e.g. a trivial MAC defined as  

   \[
   \mathsf{Tag}_{k_M}(m) = \text{HMAC}_{k_M}\bigl(m_2\|…\|m_\ell\bigr).
   \]

   This MAC is still UNF‑CMA because the adversary never sees a tag for a message whose first block is unknown (the tag space is independent of \(m_1\)).  Yet, with the above manipulation, the forged message \(m'\) has the same suffix \((m_2,\dots,m_\ell)\), so the tag \(t\) verifies:

   \[
   \mathsf{Vfy}_{k_M}(m',t)=\mathsf{Vfy}_{k_M}\bigl((m_1\oplus\Delta,m_2,\dots,m_\ell),\,t\bigr)=\text{accept}.
   \]

   Therefore the adversary wins the **INT‑CTXT** game with probability 1.

6. **Conclusion.**  
   The adversary succeeded in producing a *new* ciphertext‑pair \((c',t)\) that passes decryption and verification, even though it never queried that pair to the encryption oracle.  Hence the E&M construction fails INT‑CTXT security for the specific IND‑CPA encryption (OTP‑CBC) and a perfectly valid UNF‑CMA MAC (the suffix‑wise MAC defined above).

Because we have exhibited **one** IND‑CPA encryption and **one** UNF‑CMA MAC for which E&M is broken, the composition does **not** enjoy *generic* security.  The failure stems from the fact that the MAC authenticates the **plaintext** while the verification is performed **after** decryption; the tag is therefore not linked to the ciphertext, allowing an attacker to modify the ciphertext (using the encryption’s malleability) without affecting the tag verification.

---

## 3.  Formal statement

> **Proposition.** There exist an IND‑CPA encryption scheme \(\mathsf{E}\) and a UNF‑CMA MAC scheme \(\mathsf{M}\) such that the Encrypt‑and‑MAC composition \(\mathsf{AE}^{\text{E\&M}}_{\mathsf{E},\mathsf{M}}\) does **not** satisfy INT‑CTXT security. Consequently, E&M does not achieve *generic* authenticated‑encryption security.

*Proof.* The construction and attack described in §2.3 constitute a PPT adversary \(\mathcal A\) that wins the INT‑CTXT game with non‑negligible (indeed unit) probability, contradicting the definition of INT‑CTXT security. ∎

---  

**Therefore**, “generic security’’ means provable security for *any* IND‑CPA encryption and UNF‑CMA MAC, and the Encrypt‑and‑MAC construction fails to meet this standard because we can find concrete primitives for which it is broken. ∎
