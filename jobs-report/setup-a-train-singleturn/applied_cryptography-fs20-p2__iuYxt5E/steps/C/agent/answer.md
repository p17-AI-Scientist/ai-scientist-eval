**/app/answers/C.md**

---

## 1.  What “generic security’’ means for a composition primitive  

When we speak of *generic* (or *black‑box*) security for a composition of two primitive
schemes we adopt the following viewpoint:

* Let  
  \(\Pi_E=(\mathsf{KGen}_E,\mathsf{Enc},\mathsf{Dec})\) be a symmetric‑encryption scheme that is
  **IND‑CPA** secure, i.e. for every PPT adversary \(\mathcal A\) the advantage  

  \[
  \operatorname{Adv}^{\mathsf{IND\mhyphen CPA}}_{\Pi_E}(\mathcal A)
      =\bigl|\Pr[\mathsf{Exp}^{\mathsf{IND\mhyphen CPA}}_{\Pi_E}(\mathcal A)=1]
               -\tfrac12\bigr|
  \]

  is negligible in the security parameter.

* Let  
  \(\Pi_M=(\mathsf{KGen}_M,\mathsf{Tag},\mathsf{Vfy})\) be a MAC that is **UF‑CMA** (or, equivalently,
  INT‑CTXT) secure, i.e. for every PPT adversary \(\mathcal B\)

  \[
  \operatorname{Adv}^{\mathsf{UF\mhyphen CMA}}_{\Pi_M}(\mathcal B)
      =\Pr[\mathsf{Exp}^{\mathsf{UF\mhyphen CMA}}_{\Pi_M}(\mathcal B)=1]
  \]

  is negligible.

* A *generic* security proof for a composition method (EtM, MtE, or E&M) would show that
  **for any pair** \((\Pi_E,\Pi_M)\) satisfying the two notions above, the resulting
  scheme \(\Pi_{\text{comp}}\) is an **AE** scheme; the proof reduces the AE‑security of the
  construction to the IND‑CPA security of \(\Pi_E\) and the UF‑CMA security of \(\Pi_M\),
  without relying on any particular algebraic property of the primitives.

In other words, *generic security* means *the composition works for all IND‑CPA‑secure
encryption schemes and all UF‑CMA‑secure MACs*. If we can exhibit a single pair of
secure primitives for which the composition fails, the method cannot be generically
secure.

---

## 2.  Why the **E&M** (Encrypt‑and‑then‑MAC) composition is **not** generically secure  

Recall the E&M construction:

|  Key generation | \((k_E,k_M) \leftarrow (\mathsf{KGen}_E, \mathsf{KGen}_M)\) |
|-----------------|----------------------------------------------------------|
|  Encryption     | \(\mathsf{Enc}_{\text{E\&M}}(k_E,k_M,m) = (c,t)\) where <br> \(c \leftarrow \mathsf{Enc}_{k_E}(m)\) <br> \(t \leftarrow \mathsf{Tag}_{k_M}(c)\) |
|  Decryption     | \(\mathsf{Dec}_{\text{E\&M}}(k_E,k_M,(c,t))\) : <br> 1. if \(\mathsf{Vfy}_{k_M}(c,t)=\bot\) reject; <br> 2. else output \(\mathsf{Dec}_{k_E}(c)\). |

The MAC is applied **directly to the ciphertext**.  
Below we give a concrete counter‑example that respects the individual security
assumptions but breaks the integrity of the composed scheme.

### 2.1  The primitives used in the counter‑example  

| Primitive | Description |
|-----------|-------------|
| **Encryption** \(\Pi_E\) | A *one‑time‑pad* style stream‑cipher: pick a fresh random key \(k_E\in\{0,1\}^n\) and define \(\mathsf{Enc}_{k_E}(m)=m\oplus k_E\). This encryption is IND‑CPA secure (the ciphertext is a uniform random string independent of \(m\)). |
| **MAC** \(\Pi_M\) | **CBC‑MAC** defined for *fixed‑length* blocks (block size = \(n\) bits). The MAC is *UF‑CMA* for messages that are *exactly one block long* (the standard security proof for CBC‑MAC). It is, however, *insecure for variable‑length* messages because of the well‑known *extension attack*. |

Both primitives satisfy the required stand‑alone security notions:

* \(\Pi_E\) is perfectly IND‑CPA (the ciphertext distribution is uniform).
* \(\Pi_M\) is UF‑CMA when its message space is restricted to 1‑block inputs, which is precisely the
  space on which we will query the MAC in the construction.

### 2.2  Attack on the E&M composition  

1. **Oracle queries** – The adversary obtains two ciphertext‑tag pairs by asking the
   encryption oracle on two chosen plaintexts \(m_0,m_1\):  

   \[
   (c_0,t_0) = (m_0\oplus k_E,\; \mathsf{CBC\mbox{-}MAC}_{k_M}(c_0)),
   \qquad
   (c_1,t_1) = (m_1\oplus k_E,\; \mathsf{CBC\mbox{-}MAC}_{k_M}(c_1)).
   \]

   Because each ciphertext is exactly one block, each tag is a legitimate CBC‑MAC tag.

2. **Forge a new ciphertext‑tag pair** – Form the concatenated ciphertext  

   \[
   c^\* = c_0\;\|\,c_1
   \]

   and **reuse the second tag** \(t_1\) as the tag for the concatenated ciphertext:

   \[
   (c^\*,t_1).
   \]

   By the CBC‑MAC extension property, for any two one‑block messages \(x,y\)

   \[
   \mathsf{CBC\mbox{-}MAC}_{k_M}(x\|y) = \mathsf{CBC\mbox{-}MAC}_{k_M}(y),
   \]

   hence \(\mathsf{Vfy}_{k_M}(c^\*,t_1)=\text{accept}\).

3. **Decryption of the forged pair** – The decryption algorithm first checks the tag,
   which succeeds. It then decrypts the *entire* ciphertext \(c^\*\) block‑wise:

   \[
   \mathsf{Dec}_{k_E}(c^\*) = (c_0\oplus k_E)\;\|\;(c_1\oplus k_E) = m_0\;\|\;m_1 .
   \]

   The receiver outputs **both plaintexts** \(m_0\) and \(m_1\) even though the adversary
   never queried the encryption oracle for the *concatenated* message \(m_0\|m_1\).

The attack yields a successful *integrity* forgery: the adversary produced a
ciphertext‑tag pair that was never output by the legitimate encryption algorithm,
yet it was accepted by the decryption routine. Consequently the E&M construction
fails the INT‑CTXT (or UF‑CMA) security requirement.

### 2.3  Why the attack does **not** contradict the security of the building blocks  

* The encryption primitive was never broken – the adversary never learned any
  information about the secret key \(k_E\) beyond what IND‑CPA already permits.
* The MAC primitive was never forged on a *one‑block* message; the forged tag
  \(t_1\) is a valid tag for the *original* one‑block ciphertext \(c_1\).  
  The security proof of CBC‑MAC only guarantees unforgeability for messages of the
  **same length** as the challenge; it says nothing about tags on *longer* messages.
  Hence the MAC remains UF‑CMA on its intended domain, while the composition leaks
  a weakness when the MAC is applied to ciphertexts of *varying* length.

Thus we have exhibited a concrete pair \((\Pi_E,\Pi_M)\) that individually satisfy the
required IND‑CPA and UF‑CMA notions, yet the E&M composition does **not** satisfy
AE security. This shows that the security of E&M cannot be proven *generically*;
the composition is only secure for *restricted* classes of MACs (e.g. MACs that are
strongly unforgeable for *all* lengths, such as HMAC or CMAC). Consequently, the
E&M method is **not generically secure**.
