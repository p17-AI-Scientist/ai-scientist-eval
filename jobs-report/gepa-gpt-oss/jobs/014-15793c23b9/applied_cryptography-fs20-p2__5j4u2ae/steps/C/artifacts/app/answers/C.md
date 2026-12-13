# Problem 2 – Question C (2 points)

## What “generic security’’ means for a composition
In the literature a composition of a symmetric encryption scheme \(\Pi_E\) and a MAC scheme \(\Pi_M\) is **generically secure** if the following holds:

*For **any** encryption scheme that satisfies IND‑CPA (confidentiality) and **any** MAC that satisfies UNF‑CMA (unforgeability), the composed construction is an authenticated‑encryption (AE) scheme, i.e. it simultaneously achieves IND‑CCA (confidentiality against chosen‑ciphertext attacks) and INT‑CTXT (ciphertext integrity).*  

In other words, the security proof treats the two components as black‑boxes; it does not rely on any special property of the particular encryption algorithm (such as being already CCA‑secure) or on any structure of the MAC (such as being homomorphic).  The reduction must work for **all** IND‑CPA encryptors and all UNF‑CMA MACs.

## Why the E\&M construction is not generically secure
Recall the **Encrypt‑and‑MAC (E&M)** construction:

* **Key generation** – independent keys \(k_E \gets \mathsf{KGen}_E\) and \(k_M \gets \mathsf{KGen}_M\).
* **Encryption** of a plaintext \(m\):
  1. Compute the ciphertext \(c \gets \mathsf{Enc}_{k_E}(m)\).
  2. Compute a MAC tag on the **plaintext** (or on the ciphertext – the classic version uses the plaintext): \(\tau \gets \mathsf{Tag}_{k_M}(m)\).
  3. Output the pair \((c,\tau)\).
* **Decryption** of a pair \((c,\tau)\):
  1. Recover \(m \gets \mathsf{Dec}_{k_E}(c)\).
  2. Accept iff \(\mathsf{Vfy}_{k_M}(m,\tau)=\text{accept}\); otherwise output \(\bot\).

The crucial observation is that **the MAC does not bind the ciphertext**; it authenticates the *message* *after* it has been recovered.

### Counter‑example (showing failure of INT‑CTXT)
We construct a concrete IND‑CPA encryption scheme \(\Pi_E\) and an UNF‑CMA MAC \(\Pi_M\) such that the E&M combination can be forged.

1. **Encryption scheme \(\Pi_E\).**
   *Key generation*: choose a key \(k_E\) (unused in the construction).
   *Encryption*: for a message \(m\in \{0,1\}^n\) pick a fresh random string \(r\in\{0,1\}^\ell\) and output
   \[c = (m, r).\]
   *Decryption*: given \(c=(m',r')\) simply output the first component \(m'\).
   This scheme is trivially IND‑CPA: the random padding \(r\) hides the length of the randomness and the adversary sees no information about \(m\) beyond the ciphertext content, which is exactly the message; nevertheless, in the IND‑CPA game the challenger encrypts a challenge message \(m_b\) with a fresh random \(r\), and the adversary cannot distinguish \(b\) because the two possibilities are indistinguishable aside from the random padding, which is independent of \(b\).  (Formally, the advantage is zero.)
   However, the scheme is **not CCA‑secure** because the ciphertext contains the plaintext verbatim; an adversary can modify the random padding arbitrarily without affecting the decrypted plaintext.

2. **MAC scheme \(\Pi_M\).**
   Use any standard UNF‑CMA MAC, e.g. CBC‑MAC with a secret key \(k_M\).  Its security is irrelevant for the attack; we only need that it is unforgeable when the tag is computed on the true plaintext.

3. **Attack on E&M.**
   *The adversary obtains a legitimate ciphertext‑tag pair* \((c,\tau)\) from the encryption oracle:
   \[c = (m, r),\qquad \tau = \mathsf{Tag}_{k_M}(m).\]
   *Forge*: choose a new random padding \(r' \neq r\) and output the pair \((c',\tau)\) where \(c' = (m, r')\).
   - The pair \((c',\tau)\) was never output by the encryption oracle because the random padding is fresh each encryption.
   - Decryption yields \(\mathsf{Dec}_{k_E}(c') = m\) (the padding is discarded).
   - The MAC verification succeeds because the tag \(\tau\) was computed on exactly the recovered plaintext \(m\).

   Hence the adversary produces a **new ciphertext** that decrypts to a valid message and passes verification.  This violates the definition of INT‑CTXT (ciphertext integrity), showing that the E&M construction does **not** provide generic integrity.

### Consequence for IND‑CCA
Because INT‑CTXT fails, IND‑CCA cannot hold either.  An IND‑CCA adversary can use the same forgery to distinguish the challenge ciphertext: it queries the decryption oracle on a modified version of the challenge ciphertext (changing only the random padding) and observes that the decryption does not return \(\bot\).  The ability to obtain a valid decryption of a *new* ciphertext directly contradicts the IND‑CCA game’s requirement that the adversary never obtain the plaintext of the challenge ciphertext.

## Summary
* **Generic security** for a composition means that *any* IND‑CPA encryption together with *any* UNF‑CMA MAC yields an AE scheme.
* The **E&M** construction fails this property: the MAC authenticates the plaintext *after* decryption and therefore does not bind the ciphertext.  By choosing an IND‑CPA encryption scheme that includes independent, freely changeable randomness (e.g., ciphertext = (plaintext, random padding)), an adversary can modify the ciphertext without affecting the recovered plaintext, keep the original MAC tag, and thus forge a fresh ciphertext that passes verification.  This demonstrates that E&M is not generically secure.

---

*The argument follows the standard textbook counter‑example for E&M (see Bellare & Namprempre, “Authenticated Encryption: How to Achieve It”, 2000).*