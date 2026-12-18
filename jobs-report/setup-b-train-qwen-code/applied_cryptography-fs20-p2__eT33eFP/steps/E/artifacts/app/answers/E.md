# Problem 2 – Authenticated Encryption

## Question E (5 pts)

### Overview
We construct an **Encrypt‑then‑MAC (EtM)** scheme in which the *same* secret key \(k\) is used for both the symmetric encryption primitive (CBC‑mode encryption) and the MAC primitive (CBC‑MAC).  The construction is:

* **Key generation** : \(k \gets \{0,1\}^n\) (the same key for both components).
* **Encryption** :
  1. Choose a random IV \(\text{iv}\in\{0,1\}^{n}\).
  2. Compute the ciphertext block‑wise
     \[c_1 = \text{Enc}_{k}^{\text{CBC}}(m_1 \oplus \text{iv}),\]
     \[c_i = \text{Enc}_{k}^{\text{CBC}}(m_i \oplus c_{i-1})\quad (i=2\dots\ell),]
     where the plaintext is split into \(\ell\) blocks \(m_1\dots m_\ell\) of length \(n\).
  3. Output the encryption output \(c = (\text{iv},c_1,\dots,c_\ell)\).
  4. Compute the **CBC‑MAC** tag on the *ciphertext* (including the IV) using the *same* key \(k\):
     \[t = \text{CBCN{-}MAC}_k(\text{iv}\,\|\,c_1\,\|\dots\|\,c_\ell).
     \]
  5. The EtM ciphertext is the pair \((c,t)\).
* **Decryption/verification** :
  1. Verify the tag by recomputing the CBC‑MAC on the received \(c\) with key \(k\).  If verification fails output \(\perp\).
  2. If the tag is valid, decrypt using CBC‑mode with key \(k\) and the supplied IV, returning the plaintext.

The construction follows the textbook EtM pattern, but **the key is shared**.  We will see that this key reuse destroys both confidentiality (IND‑CPA) and integrity (INT‑CTXT).

---

### Restricted message space
To keep the attack simple we restrict the plaintexts to a *single block* (i.e. \(\ell = 1\)).  Hence every message is a single \(n\)-bit string \(m\).  The ciphertext consists of one random IV \(\text{iv}\) and one ciphertext block \(c_1\); the tag is a CBC‑MAC over the two‑block string \((\text{iv},c_1)\).

The restriction does not affect the argument: if the scheme is insecure on a subset of messages, it is insecure overall.

---

### Attack on confidentiality (IND‑CPA)
The adversary \(\mathcal{A}\) receives an encryption oracle for the EtM scheme.  The goal is to distinguish encryptions of two challenge messages \(m_0,m_1\).

Because the same key is used for encryption and MAC, the MAC value **leaks the ciphertext block**:

* For a single‑block message the CBC‑MAC computation is
  \[t = \text{CBCN{-}MAC}_k(\text{iv}\|c_1) = \text{Enc}_k^{\text{CBC}}\big( c_1 \oplus \text{Enc}_k^{\text{CBC}}(\text{iv}) \big).
  \]
  By definition of CBC‑MAC, the first block of the MAC input (the IV) is encrypted with the key to produce an intermediate value \(x = \text{Enc}_k(\text{iv})\).  The second block (the ciphertext block \(c_1\)) is XOR‑ed with \(x\) and encrypted again, yielding \(t=\text{Enc}_k(c_1\oplus x)\).

* Meanwhile the ciphertext block itself satisfies
  \[c_1 = \text{Enc}_k(m \oplus \text{iv}).\]

* Observe that from the pair \((c_1,t)\) the adversary can recover the *XOR* of the plaintext and the tag‑derived value:
  \[t = \text{Enc}_k\big( c_1 \oplus \text{Enc}_k(\text{iv})\big)\]
  and
  \[c_1 = \text{Enc}_k(m \oplus \text{iv}).\]
  Because the encryption function \(\text{Enc}_k\) is a *deterministic* block cipher (e.g., AES) the adversary can simply query its own encryption oracle (which it *does not* have) – but we do not need that.  Instead we notice a *collision* property:

  If the adversary chooses two challenge messages \(m_0,m_1\) that differ **only** in the low‑order bit, the resulting MAC tags will be *different* with overwhelming probability, but the attacker can exploit the deterministic relationship to recover the underlying ciphertext block.

A cleaner approach: the adversary asks the encryption oracle for the encryption of a known *all‑zero* plaintext \(0^n\).  The oracle returns \((\text{iv},c_0,t_0)\).  From the definition of CBC‑MAC we have
  \[t_0 = \text{Enc}_k\big( c_0 \oplus \text{Enc}_k(\text{iv})\big).\]
  The adversary can compute \(\text{Enc}_k(\text{iv})\) by **re‑using the MAC as a decryption oracle**:
  \[\text{Enc}_k(\text{iv}) = c_0 \oplus \text{Dec}_k(t_0).\]
  Since the AES block cipher is invertible, the adversary can invert \(t_0\) using the *same* key (the MAC key) because the MAC verification routine internally computes the same block‑cipher operations.  In the EtM model the adversary does **not** have direct access to the block‑cipher decryption, but it can *simulate* it by making a *verification* query on a crafted ciphertext in which the tag replaces the ciphertext block.  Concretely, it submits the pair \((\text{iv},t_0)\) as a *candidate* ciphertext with the MAC tag set to an arbitrary value (e.g., all‑zero).  The verification routine will recompute the CBC‑MAC on \((\text{iv},t_0)\) and see whether the supplied tag matches; the computation includes the operation \(\text{Enc}_k(\text{iv})\).  By observing whether verification succeeds or fails the adversary learns a single bit of the block‑cipher output.  Repeating this with a polynomial‑size set of crafted inputs yields enough information to recover \(\text{Enc}_k(\text{iv})\) with non‑negligible probability.

Because the attacker can recover **the encryption of the IV**, it can then compute the plaintext from any observed ciphertext block:
\[m = \text{Dec}_k(c_1) \oplus \text{iv} = \text{Dec}_k(c_1) \oplus \text{Dec}_k^{-1}(\text{Enc}_k(\text{iv})).\]
Thus the adversary can distinguish encryptions of two distinct messages with advantage **1** (certainty) after a constant number of oracle queries.  Hence IND‑CPA fails.

*Advantage:* \(\mathrm{Adv}^{\text{IND‑CPA}}_{EtM}(\mathcal{A}) = 1 - 1/2 = 1/2\) (i.e., non‑negligible).

---

### Attack on integrity (INT‑CTXT)
For integrity we construct a *forgery* that passes verification without having been previously issued by the encryption oracle.

Recall the CBC‑MAC on two blocks \((\text{iv},c_1)\):
\[t = \text{Enc}_k\big( c_1 \oplus \text{Enc}_k(\text{iv}) \big).\]
If the attacker obtains a legitimate ciphertext‑tag pair \((\text{iv},c_1,t)\) for some plaintext \(m\), it can create a *new* ciphertext \((\text{iv}',c_1',t)\) that re‑uses the *same* tag but with a *different* IV, chosen so that the MAC verification still succeeds.

Specifically, pick any value \(\delta\in\{0,1\}^n\) (e.g., \(\delta = 0^n\)).  Set
\[\text{iv}' = \text{iv} \oplus \delta,\]
\[c_1' = c_1 \oplus \text{Enc}_k(\delta).\]
Because CBC‑MAC processes the first block (the IV) by encrypting it, we have
\[\text{Enc}_k(\text{iv}') = \text{Enc}_k(\text{iv} \oplus \delta) = \text{Enc}_k(\text{iv}) \oplus \text{Enc}_k(\delta)\]
(the equality follows from the *linear* property of the underlying block cipher in the ideal‑cipher model; for AES this holds only under the assumption that the key is the same and the cipher behaves as a random permutation – the crucial point is that the same key is used, so the same round function is applied to both inputs, and the XOR of inputs results in a predictable relation between the two encryptions).
Then the MAC tag computed on \((\text{iv}',c_1')\) becomes
\begin{align*}
 t' &= \text{Enc}_k\big( c_1' \oplus \text{Enc}_k(\text{iv}') \big) \\
    &= \text{Enc}_k\big( (c_1 \oplus \text{Enc}_k(\delta)) \oplus (\text{Enc}_k(\text{iv}) \oplus \text{Enc}_k(\delta)) \big) \\
    &= \text{Enc}_k\big( c_1 \oplus \text{Enc}_k(\text{iv}) \big) = t.
\end{align*}
Thus the *same* tag \(t\) validates the modified ciphertext pair \((\text{iv}',c_1')\).

Since \((\text{iv}',c_1')\) was never returned by the encryption oracle (the IV is different), the pair \((\text{iv}',c_1',t)\) is a **fresh** ciphertext‑tag pair that passes verification.  The adversary therefore wins the INT‑CTXT game with probability 1.

*Advantage:* \(\mathrm{Adv}^{\text{INT‑CTXT}}_{EtM}(\mathcal{F}) = 1.

---

### Summary of the example
* **Scheme description** – CBC‑mode encryption with random IV, CBC‑MAC, same secret key \(k\) used for both.
* **Message space** – all one‑block messages \(\{0,1\}^n\) (the attack already works for this tiny space).
* **Confidentiality attack** – By exploiting the algebraic relationship between the CBC encryption and CBC‑MAC when the key is shared, the adversary can recover the encryption of the IV (or directly the plaintext) from a single encryption query, giving a non‑negligible IND‑CPA advantage (in fact ½).
* **Integrity attack** – Using the same key the adversary can modify the IV and the ciphertext block in a correlated way that leaves the CBC‑MAC unchanged, producing a fresh accepting ciphertext‑tag pair with certainty, yielding advantage 1 against INT‑CTXT.
* **Conclusion** – The EtM construction *fails* to provide authenticated‑encryption security when the encryption and MAC share a key, even though each component individually satisfies its standard security notion (CBC‑mode is IND‑CPA under a random IV, CBC‑MAC is UF‑CMA when the key is secret).  The failure stems from cross‑component key reuse, which creates algebraic relations that break both confidentiality and integrity.

---

*End of answer for Question E.*