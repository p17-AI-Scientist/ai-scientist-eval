# Problem 2 – Authenticated Encryption

## Question F (2 pts)

### Using a Key‑Derivation Function to avoid key‑reuse in EtM

In the EtM example of Question E the same secret key \(k\) was used for both CBC‑mode encryption and CBC‑MAC.  This created algebraic relations between the ciphertext and the MAC tag that enabled the attacks on confidentiality and integrity.  The standard remedy is to **derive two independent keys** from a single master secret using a **Key‑Derivation Function (KDF)**.

#### KDF‑based key separation
1. **Master key generation** – The system draws a random master secret \(K\) of sufficient length (e.g., 256 bits).
2. **Derivation** – Apply a cryptographic KDF (e.g., HKDF, HMAC‑based KDF, or a hash‑based KDF) with distinct domain‑separating labels:
   \[k_E = \mathrm{KDF}(K, \text{"enc"}) ,\qquad k_M = \mathrm{KDF}(K, \text{"mac"}) .\]
   The labels (or context strings) must be *public* but different, guaranteeing that the outputs are pseudorandom and **independent** with overwhelming probability, even though they originate from the same master secret.
3. **Use in EtM** – The encryption algorithm receives \(k_E\) and the MAC algorithm receives \(k_M\).  All remaining steps of the EtM construction stay unchanged.

#### Why this solves the attacks
* **Independence of keys** eliminates the algebraic link between the block‑cipher operations performed in CBC encryption and those performed in CBC‑MAC.  The tag is now a function of \(k_M\) while the ciphertext is a function of \(k_E\); knowledge of one gives no information about the other (under the pseudorandomness property of the KDF).
* The **confidentiality attack** in Question E relied on being able to compute \(\text{Enc}_k(\text{iv})\) from the tag because the same key was used.  With separate keys the MAC tag no longer contains any encryptions under \(k_E\), so an adversary cannot recover the encryption of the IV or the plaintext from the tag.
* The **integrity forgery** exploited the linearity of CBC‑MAC when the same key encrypted both the IV and the ciphertext block, allowing the attacker to adjust the IV and ciphertext in a correlated way that leaves the tag unchanged.  If the MAC key is independent, the relation \(t = \text{Enc}_{k_M}(c_1 \oplus \text{Enc}_{k_M}(\text{iv}))\) is unrelated to the encryption of \(c_1\) under \(k_E\).  Changing the IV or ciphertext block does not preserve the tag, so any modification will be detected with overwhelming probability.

#### Security assumptions on the KDF
* The KDF must be a **pseudorandom function** (PRF) or at least a **collision‑resistant** hash‑based extractor when given a uniform master key.  Formally, for any PPT distinguisher the outputs \(k_E\) and \(k_M\) are indistinguishable from independent random keys.
* Domain separation strings (e.g., "enc" and "mac") must be distinct and unambiguous, ensuring the derived keys are independent even if the master key is reused for many purposes.

Under these assumptions the EtM construction with derived keys satisfies the *generic* security proof of EtM (see Question D): the IND‑CPA security of the encryption component uses \(k_E\) and the UF‑CMA security of the MAC component uses \(k_M\).  Because the keys are independent, the reduction is valid and the scheme is an authenticated‑encryption scheme.

---

**Conclusion:** A KDF serves as a disciplined method to split a single master secret into separate encryption and MAC keys, thereby removing the key‑reuse vulnerability demonstrated in the EtM example and restoring both confidentiality and integrity guarantees.

---

*End of answer for Question F.*