# Problem 2 – Authenticated Encryption  
**Answer file:** `/app/answers/B.md`

---  

## 1.  Notation  

* Let  

  * \( \mathsf{E} = (\mathsf{KGen}_E,\mathsf{Enc},\mathsf{Dec}) \) be a **symmetric‑encryption** scheme.  
  * \( \mathsf{M} = (\mathsf{KGen}_M,\mathsf{Tag},\mathsf{Vfy}) \) be a **message‑authentication code** (MAC) scheme.  

* For a security parameter \( n \) the key generation algorithms output keys  

  \[
  k_E \leftarrow \mathsf{KGen}_E(1^n), \qquad
  k_M \leftarrow \mathsf{KGen}_M(1^n).
  \]

* Throughout we write \( \| \) for concatenation of bit‑strings.  

The goal is to obtain an **AE** scheme  

\[
\mathsf{AE} = (\mathsf{KGen}_{AE},\mathsf{AE.Enc},\mathsf{AE.Dec})
\]

by **generic composition** of \( \mathsf{E} \) and \( \mathsf{M} \). Three classic ways to do this are listed below.

---

## 2.  Encrypt‑then‑MAC (EtM)

### 2.1  Construction  

1. **Key generation**  

   \[
   (k_E,k_M) \leftarrow \mathsf{KGen}_E(1^n) \;\|\; \mathsf{KGen}_M(1^n).
   \]

2. **Encryption** on a plaintext \( m \)  

   \[
   \begin{aligned}
   c &\leftarrow \mathsf{Enc}_{k_E}(m) \\
   t &\leftarrow \mathsf{Tag}_{k_M}(c) \\
   \text{output } \; \mathsf{AE.Enc}_{(k_E,k_M)}(m) &= (c,t).
   \end{aligned}
   \]

3. **Decryption** on a ciphertext‑pair \( (c,t) \)  

   \[
   \begin{aligned}
   &\text{if } \mathsf{Vfy}_{k_M}(c,t)=\text{reject} \text{ then output } \bot;\\
   &\text{else } m \leftarrow \mathsf{Dec}_{k_E}(c); \\
   &\text{output } m .
   \end{aligned}
   \]

### 2.2  Correctness  

If the underlying primitives are correct, then for every \(m\)

\[
\mathsf{Dec}_{k_E}\bigl(\mathsf{Enc}_{k_E}(m)\bigr)=m 
\quad\text{and}\quad 
\mathsf{Vfy}_{k_M}\bigl(\mathsf{Enc}_{k_E}(m),\mathsf{Tag}_{k_M}(\mathsf{Enc}_{k_E}(m))\bigr)=\text{accept},
\]

hence \(\mathsf{AE.Dec}\) always returns the original \(m\).

### 2.3  Security intuition  

* The MAC authenticates the **ciphertext** *c*.  
* An adversary who modifies *c* will almost certainly cause verification to reject, preventing a decryption oracle from ever be handed a malformed ciphertext.  
* When the MAC is **UNF‑CMA** (strongly unforgeable) and the encryption is IND‑CPA, the composed scheme is provably IND‑CCA (and therefore IND‑CPA + INT‑CTXT) – the classic *Encrypt‑then‑MAC theorem*.

---

## 3.  MAC‑then‑Encrypt (MtE)

### 3.1  Construction  

1. **Key generation** – as in EtM, output a pair \((k_E,k_M)\).

2. **Encryption**  

   \[
   \begin{aligned}
   t &\leftarrow \mathsf{Tag}_{k_M}(m)\\
   c &\leftarrow \mathsf{Enc}_{k_E}(m\|t) \\
   \text{output } \; \mathsf{AE.Enc}_{(k_E,k_M)}(m) &= c .
   \end{aligned}
   \]

   The MAC tag is appended to the plaintext **before** encryption; the resulting ciphertext hides both the message and the tag.

3. **Decryption**  

   \[
   \begin{aligned}
   (m\|t) &\leftarrow \mathsf{Dec}_{k_E}(c) \\
   \text{if } \mathsf{Vfy}_{k_M}(m,t)=\text{reject} \text{ then output } \bot;\\
   \text{else output } m .
   \end{aligned}
   \]

### 3.2  Correctness  

If both primitives are correct, decryption yields \((m,t)\) and the verification succeeds, so the original message is recovered.

### 3.3  Security remarks  

* The MAC authenticates the *plaintext*, but the tag is hidden inside the ciphertext.  
* A replay attack that re‑encrypts a previously observed ciphertext is not prevented by the MAC alone, because the MAC is never verified until after decryption.  
* When the encryption scheme is **IND‑CPA** *and* **CCA‑secure** (i.e., provides integrity of ciphertexts itself), MtE can yield AE, but with a *CPA‑only* encryption the construction is **not** guaranteed to give INT‑CTXT security.  Counter‑examples exist (e.g., using a deterministic encryption that leaks tag‑related structure).  

Thus MtE is only safe under additional assumptions such as a **CCA‑secure** encryption or a MAC that is **strongly** unforgeable *and* the encryption scheme is **authenticated** (i.e., already provides integrity).

---

## 4.  Encrypt‑and‑MAC (E&M)

### 4.1  Construction  

1. **Key generation** – again output \((k_E,k_M)\).

2. **Encryption**  

   \[
   \begin{aligned}
   c &\leftarrow \mathsf{Enc}_{k_E}(m)\\
   t &\leftarrow \mathsf{Tag}_{k_M}(m)\\
   \text{output } \; \mathsf{AE.Enc}_{(k_E,k_M)}(m) &= (c,t).
   \end{aligned}
   \]

   The MAC is computed **over the original plaintext**, not over the ciphertext.

3. **Decryption**  

   \[
   \begin{aligned}
   m &\leftarrow \mathsf{Dec}_{k_E}(c)\\
   \text{if } \mathsf{Vfy}_{k_M}(m,t)=\text{reject} \text{ then output } \bot;\\
   \text{else output } m .
   \end{aligned}
   \]

### 4.2  Correctness  

Directly follows from correctness of the underlying encryption and MAC.

### 4.3  Security observations  

* The MAC protects the **plaintext** for integrity, while the encryption protects confidentiality.  
* Because the tag is not bound to the ciphertext, an adversary can mount a **cut‑and‑paste** attack: replace the ciphertext *c* with a ciphertext of a different message *m′* (if the encryption scheme is malleable) while keeping the original tag *t*. The verification step will still accept *t* (it authenticates *m′* if *t* happened to be a valid tag for *m′*; otherwise it will reject).  
* In the generic case, E&M does **not** give INT‑CTXT security even if both components are individually IND‑CPA and UNF‑CMA.  The construction is insecure unless the encryption scheme is **non‑malleable** (e.g., a CCA‑secure scheme) *and* the MAC is strongly unforgeable.  

Consequently, **Encrypt‑then‑MAC** is the only composition that is provably secure **without extra assumptions** on the underlying primitives.

---

## 5.  Summary table  

| Composition | Ciphertext produced | Verification point | Typical security guarantee (with only IND‑CPA encryption + UNF‑CMA MAC) |
|-------------|--------------------|--------------------|--------------------------------------------------------------------------|
| **Encrypt‑then‑MAC (EtM)** | \((c,t)\) with \(c=\mathsf{Enc}_{k_E}(m)\), \(t=\mathsf{Tag}_{k_M}(c)\) | Verify *t* **before** decryption | Gives IND‑CCA (hence IND‑CPA + INT‑CTXT). Proven secure. |
| **MAC‑then‑Encrypt (MtE)** | \(c=\mathsf{Enc}_{k_E}(m\|t)\) with \(t=\mathsf{Tag}_{k_M}(m)\) | Verify *t* **after** decryption | Secure only if encryption is already CCA‑secure; otherwise may fail INT‑CTXT. |
| **Encrypt‑and‑MAC (E&M)** | \((c,t)\) with \(c=\mathsf{Enc}_{k_E}(m)\), \(t=\mathsf{Tag}_{k_M}(m)\) | Verify *t* **after** decryption | Generally insecure; needs non‑malleable encryption + strong MAC. |

---

**Conclusion.**  
The three generic compositions differ in where the MAC is applied (on the ciphertext, on the plaintext, or on the plaintext before encryption).  Only **Encrypt‑then‑MAC** enjoys a clean, assumption‑minimal security proof: an IND‑CPA encryption combined with a UF‑CMA MAC yields a fully authenticated‑encryption scheme.  The other two constructions can be made secure, but they require stronger assumptions on the encryption primitive (e.g., CCA security) or on the MAC (strong unforgeability), and therefore are not preferred in practice. ∎
