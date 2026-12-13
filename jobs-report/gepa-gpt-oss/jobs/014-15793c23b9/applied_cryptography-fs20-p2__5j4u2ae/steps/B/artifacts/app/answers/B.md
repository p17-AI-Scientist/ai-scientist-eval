# Problem 2 – Question B (6 points)

## Composing a symmetric encryption scheme and a MAC
Let
- $\Pi_E = (\mathsf{KGen}_E, \mathsf{Enc}, \mathsf{Dec})$ be a symmetric encryption scheme, and
- $\Pi_M = (\mathsf{KGen}_M, \mathsf{Tag}, \mathsf{Vfy})$ be a message‑authentication code (MAC) scheme.
Both algorithms are assumed to be **probabilistic polynomial‑time (PPT)** and to use independent keys drawn from their respective key‑generation procedures.

When we combine $\Pi_E$ and $\Pi_M$ we obtain an **authenticated‑encryption (AE)** construction. Three classic ways of arranging the two primitives are

1. **Encrypt‑then‑MAC (EtM)**
2. **MAC‑then‑Encrypt (MtE)**
3. **Encrypt‑and‑MAC (E\&M)**

Below we describe each construction precisely, give the resulting algorithms, and discuss the main security intuition.

---

## 1. Encrypt‑then‑MAC (EtM)
### Algorithms
1. **Key generation**
   ```
   (k_E, k_M) \gets (\mathsf{KGen}_E(1^\lambda), \mathsf{KGen}_M(1^\lambda))
   ```
2. **Encryption** (on a plaintext $m$ and optional associated data $ad$):
   1. Compute the ciphertext of the encryption primitive (including any randomness $r$ that the encryption algorithm uses):
      $$c \gets \mathsf{Enc}_{k_E}(m)$$
   2. Compute a MAC tag over the *entire* ciphertext (and often also over $ad$):
      $$\tau \gets \mathsf{Tag}_{k_M}(c)$$
   3. Output the authenticated ciphertext
      $$\mathsf{CT} := (c,\tau).$$
3. **Decryption** (on a pair $(c,\tau)$):
   1. Verify the tag first:
      $$\text{if } \neg\mathsf{Vfy}_{k_M}(c,\tau) \text{ then output } \bot.$$   
   2. If verification succeeds, decrypt the ciphertext:
      $$m \gets \mathsf{Dec}_{k_E}(c).$$
   3. Output $m$.

### Security intuition
- The MAC protects the *ciphertext* against any tampering. Because the tag is checked **before** decryption, a forger that alters $c$ will be rejected and never causes $\mathsf{Dec}$ to be invoked on malformed data.
- If $\Pi_E$ is IND‑CPA and $\Pi_M$ is UNF‑CMA (unforgeable under chosen‑message attacks), the composition is provably IND‑CCA and INT‑CTXT secure. This is the most widely recommended composition.

---

## 2. MAC‑then‑Encrypt (MtE)
### Algorithms
1. **Key generation**
   ```
   (k_E, k_M) \gets (\mathsf{KGen}_E(1^\lambda), \mathsf{KGen}_M(1^\lambda))
   ```
2. **Encryption** (on plaintext $m$):
   1. Compute a MAC tag on the *plaintext* (sometimes also on associated data):
      $$\tau \gets \mathsf{Tag}_{k_M}(m).$$
   2. Concatenate the tag to the message: $m' = m \| \tau$.
   3. Encrypt the concatenated string with the encryption primitive:
      $$c \gets \mathsf{Enc}_{k_E}(m').$$
   4. Output the ciphertext $c$.
3. **Decryption** (on ciphertext $c$):
   1. Decrypt first:
      $$m' \gets \mathsf{Dec}_{k_E}(c).$$
   2. Split $m'$ into $m$ and $\tau$ (the tag length is known from the MAC scheme).
   3. Verify the tag:
      $$\text{if } \mathsf{Vfy}_{k_M}(m,\tau) \text{ then output } m \text{ else } \bot.$$

### Security intuition
- The MAC authenticates the *plaintext* and is hidden inside the ciphertext.  If an adversary modifies $c$, after decryption she obtains a different $m'$, but the tag $\tau$ is also modified in an unknown way, making it extremely unlikely that $\mathsf{Vfy}$ still accepts.
- Unfortunately, MtE **does not** automatically inherit IND‑CCA security from IND‑CPA of $\Pi_E$ and UNF‑CMA of $\Pi_M$.  Certain encryption schemes (e.g., deterministic or malleable modes) can leak information about the tag, leading to attacks.  Consequently, MtE is generally considered weaker than EtM unless the encryption primitive is *authenticated* itself (e.g., a CCA‑secure encryption).

---

## 3. Encrypt‑and‑MAC (E\&M)
### Algorithms
1. **Key generation**
   ```
   (k_E, k_M) \gets (\mathsf{KGen}_E(1^\lambda), \mathsf{KGen}_M(1^\lambda))
   ```
2. **Encryption** (on plaintext $m$):
   1. Compute the ciphertext under the encryption scheme:
      $$c \gets \mathsf{Enc}_{k_E}(m).$$
   2. Independently compute a MAC tag on the *plaintext* (or on the ciphertext – both variants exist; the classic definition uses the plaintext):
      $$\tau \gets \mathsf{Tag}_{k_M}(m).$$
   3. Output the pair $(c,\tau)$.
3. **Decryption** (on $(c,\tau)$):
   1. Decrypt the ciphertext:
      $$m \gets \mathsf{Dec}_{k_E}(c).$$
   2. Verify the MAC on the recovered plaintext:
      $$\text{if } \mathsf{Vfy}_{k_M}(m,\tau) \text{ then output } m \text{ else } \bot.$$

### Security intuition
- Both primitives are applied *independently*.  The MAC does **not** protect the ciphertext; an attacker can alter $c$ and, after decryption, the MAC verification will typically fail (since $\tau$ authenticates the original $m$).  However, because verification occurs **after** decryption, a malformed ciphertext may be fed to $\mathsf{Dec}$, potentially exposing decryption‑side channels or padding‑oracle vulnerabilities.
- The construction is secure **only if** the underlying encryption scheme already provides IND‑CCA security; otherwise an attacker can exploit decryption of altered ciphertexts before the MAC check.
- Consequently, E\&M is the least preferred composition method in practice.

---

## 4. Summary table
| Composition | What is MACed? | Verification point | Typical security guarantee (with standard CPA‑secure encryption & UNF‑CMA MAC) |
|-------------|----------------|-------------------|------------------------------------------------------------------------------------------|
| **EtM** (Encrypt‑then‑MAC) | Ciphertext (and optional AD) | *Before* decryption | IND‑CCA + INT‑CTXT (provably secure) |
| **MtE** (MAC‑then‑Encrypt) | Plaintext (or AD) | *After* decryption | May achieve IND‑CCA only if encryption is already CCA‑secure; otherwise vulnerable |
| **E&M** (Encrypt‑and‑MAC) | Plaintext (or ciphertext) – independently | *After* decryption | Secure only when encryption is CCA‑secure; otherwise decryption of unauthenticated ciphertexts can be abused |

---

**Conclusion** – The textbook‑recommended way to obtain an authenticated‑encryption scheme from a generic encryption algorithm and a MAC is **Encrypt‑then‑MAC**.  It cleanly separates confidentiality (encryption) from integrity (MAC) and provably yields both IND‑CPA confidentiality and INT‑CTXT authenticity under standard assumptions.  The other two compositions can be insecure unless additional, stronger assumptions about the encryption primitive are made.

---

*The definitions follow the standard presentations found in modern cryptography references (e.g., Bellare & Namprempre 2000; Rogaway & Shrimpton 2004).*