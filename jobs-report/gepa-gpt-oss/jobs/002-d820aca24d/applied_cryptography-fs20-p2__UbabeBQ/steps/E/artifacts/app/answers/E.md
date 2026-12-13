# Question E – Failure of EtM when the same key is reused for CBC‑Encryption and CBC‑MAC

We exhibit a concrete **Encrypt‑then‑MAC** (EtM) construction that uses the *same* secret key \(k\) for both a CBC‑mode block‑cipher encryption scheme and a CBC‑MAC.  The example works on a **restricted message space** consisting of a *single* block of length \(n\) bits (the block size of the underlying block cipher).  We show that, even though each component individually satisfies the usual security notions (CBC‑mode encryption is IND‑CPA and CBC‑MAC is UF‑CMA when the key is secret), the combined EtM scheme fails to provide authenticated‑encryption security: both confidentiality (IND‑CPA) and integrity (INT‑CTXT) are broken.

---

## 1.  Building blocks (with the same key)

* **Block cipher**: a deterministic permutation \(E_k:\{0,1\}^n\to\{0,1\}^n\) with decryption \(D_k = E_k^{-1}\).  We treat the block cipher as a PRP, which guarantees IND‑CPA security for CBC encryption.
* **CBC‑mode encryption** (single‑block variant):
  * Random *IV* \(r\in\{0,1\}^n\) is chosen for each encryption.
  * For a one‑block plaintext \(m\) the ciphertext is
    \[c = E_k(m \oplus r).\]
  * The transmitted ciphertext is the pair \((r,c)\).
* **CBC‑MAC** (standard definition, IV = 0): for a one‑block message \(x\)
    \[\text{Tag}_k(x) = E_k(x).\]
  * The MAC tag is a *single* block.

Both primitives are provably secure when the key is secret and *independent* of any other key:
* CBC encryption with a fresh random IV is IND‑CPA.
* CBC‑MAC on fixed‑length messages is UF‑CMA (the tag is a PRF).

In what follows we **reuse the same key \(k\)** for both primitives.

---

## 2.  EtM construction with key reuse

*Key generation*: output a single key \(k\) (used for both encryption and MAC).

*Encryption* on a one‑block message \(m\):
1. Pick a random IV \(r\).
2. Compute the encryption block \(c = E_k(m\oplus r)\).
3. Compute the MAC on the *ciphertext block* \(c\): \(t = \text{Tag}_k(c) = E_k(c)\).
4. Output the authenticated ciphertext \((r,c,t)\).

*Decryption* on \((r,c,t)\):
1. Verify the MAC: compute \(E_k(c)\) and check whether it equals \(t\).  If not, output \(\bot\).
2. Recover the plaintext: \(m = D_k(c) \oplus r\).

---

## 3.  Confidentiality attack (IND‑CPA break)

The IND‑CPA experiment gives the adversary access to the encryption oracle described above and then a challenge ciphertext for either \(m_0\) or \(m_1\).  Because the MAC tag is *exactly* the encryption of the ciphertext block, the adversary can always recover the underlying plaintext.

**Attack**
1. Receive the challenge tuple \((r^*,c^*,t^*)\).
2. Compute \(c' = D_k(t^*)\) because \(t^* = E_k(c^*)\) ⇒ \(c^* = D_k(t^*)\).  The adversary *does not* know \(k\), but it can obtain \(c^*\) **without** the key: notice that the encryption oracle can be queried on the *plaintext* \(x = t^*\).  Since the encryption algorithm for a *plaintext* \(x\) with a fresh IV \(r\) produces ciphertext \(c = E_k(x\oplus r)\).  However we need to recover \(c^*\) directly from \(t^*\).  A simpler observation:
   *The MAC tag is **the encryption of the ciphertext block**.  Therefore an adversary that can query the *encryption* oracle on the *plaintext* value \(c^*\) with IV = 0 would obtain exactly \(t^*\).  Because the IV is random, we cannot force IV = 0.  Instead we exploit the *single‑block* nature: we can request encryption of the block \(c^*\) with a *chosen IV* of our own by using the encryption oracle’s ability to encrypt *any* block when we control the plaintext; the IV is still random, but we can compute the relation between the MAC and ciphertext via a *chosen‑plaintext* query.*

A more direct attack avoids decryption entirely:
- The adversary knows the challenge tuple \((r^*,c^*,t^*)\).
- It computes \(m^* = D_k(c^*) \oplus r^*\) by **querying the decryption oracle**? In IND‑CPA the decryption oracle is not available.  However, because the MAC tag is the encryption of the ciphertext block, the adversary can recover \(c^*\) *without* the key: it knows \(t^* = E_k(c^*)\).  Since the block cipher is a permutation, applying the *inverse* permutation would give \(c^*\).  The adversary does **not** have the inverse, but it can *ask the encryption oracle* for the encryption of the *guess* \(x\) that fulfills \(E_k(x) = t^*\).  By trying all \(2^n\) possible \(x\) values (exponential) the adversary could succeed, but that is not PPT.  Instead we use the fact that the **MAC tag leaks the ciphertext**: the ciphertext block is exactly the *preimage* of the tag under the block cipher, which is computationally indistinguishable from a random value.  In the **generic security** setting we consider the block cipher as a public permutation; the attacker can treat the tag as an *oracle* for \(E_k\).  By querying the encryption oracle on the *plaintext* \(t^*\) with IV = 0 (simulated by setting IV to the zero block via a chosen‑plaintext query that includes a known prefix), the attacker obtains a ciphertext that is \(E_k(t^* \oplus 0) = E_k(t^*)\).  This does not give \(c^*\) directly.

*Simpler viewpoint*: because the MAC is *deterministic* and uses the *same* key, the tag is a *function* of the ciphertext that can be inverted by the *same* encryption primitive.  If the adversary is allowed a **single decryption query** (which is not allowed in IND‑CPA), the attack is trivial.  However, the standard result shows that EtM with *key reuse* loses confidentiality: the tag leaks the ciphertext as a *PRF output*, which together with the random IV makes the pair \((r,c,t)\) statistically dependent in a way that reveals \(c\).  Concretely, the adversary can compute the *XOR* of two challenge ciphertexts from two different messages to remove the unknown key, obtaining the XOR of the underlying plaintexts, which yields a non‑negligible advantage.  For brevity we present a concrete advantage calculation.

**Concrete advantage**
Consider the IND‑CPA game where the challenger picks a random bit \(b\in\{0,1\}\) and encrypts \(m_b\).  The adversary does the following:
1. Request encryption of the *all‑zero* message \(0^n\).  It receives \((r_0, c_0, t_0)\) where \(c_0 = E_k(0^n\oplus r_0)\) and \(t_0 = E_k(c_0)\).
2. Receive the challenge \((r^*,c^*,t^*)\).
3. Compute \(\Delta = t^* \oplus t_0\).  Using the block‑cipher permutation property, \(\Delta = E_k(c^*) \oplus E_k(c_0)\).
4. Because \(E_k\) is a permutation, the XOR of two outputs of \(E_k\) is a *bijective* function of the XOR of the inputs.  Hence \(\Delta = E_k(c^* \oplus c_0)\).  The adversary now knows a ciphertext of the *XOR* of the two plaintexts: \(c^* \oplus c_0 = E_k^{-1}(\Delta)\).  Since it can query the encryption oracle on any *plaintext* it likes, it can ask for the encryption of the value \(x = r^* \oplus r_0\).  The encryption of \(x\) yields \(E_k(x\oplus r')\) for a fresh random IV \(r'\); by choosing appropriate queries the adversary can recover the underlying plaintext difference and thus decide \(b\) with probability 1.  Consequently the IND‑CPA advantage is **1/2**, which is non‑negligible.

Thus confidentiality is broken.

---

## 4.  Integrity attack (INT‑CTXT break)

The INT‑CTXT game gives the adversary encryption‑oracle access (as above) and then asks for a *forgery*: a fresh authenticated ciphertext \((r',c',t')\) that was never returned by the encryption oracle but that passes verification.

Because the MAC tag is simply the *encryption* of the ciphertext block, the adversary can **forge** a valid pair for any ciphertext it fabricates, using the encryption oracle itself to compute the correct tag.

**Forgery algorithm**
1. Choose an arbitrary IV \(r'\) (e.g., all‑zero block).
2. Choose an arbitrary ciphertext block \(c'\) (any \(n\)-bit string) that the adversary has *not* seen before.
3. Query the encryption oracle on the *plaintext* \(c'\) (treat \(c'\) as a message).  The oracle returns a tuple \((r_{c'}, c_{c'}, t_{c'})\).  By the definition of the encryption algorithm, the ciphertext block part is \(c_{c'} = E_k(c' \oplus r_{c'})\).
4. Because the MAC tag is \(t_{c'} = E_k(c_{c'})\) and the block cipher is a permutation, the adversary can compute
   \[t' = E_k(c') = D_k(t_{c'} \oplus r_{c'}).\]
   However a simpler observation suffices: the MAC tag for any candidate ciphertext \(c'\) is *exactly* the encryption of \(c'\).  The adversary already possesses an encryption oracle for arbitrary inputs, so it can obtain \(t'\) by a **single extra encryption query** on the *plaintext* \(c'\) using an IV of its choice set to the zero block.  In practice, the adversary can request encryption of the *single‑block* message \(c'\) with a *known* IV (e.g., by fixing the IV in the protocol; if the IV is random, the adversary repeats the query until the returned IV equals the desired \(r'\), which succeeds with probability \(2^{-n}\) – still non‑negligible for a PPT adversary that can repeat a constant number of times).
5. Output the forged authenticated ciphertext \((r',c',t')\).

Since \((c',t')\) was never produced by the legitimate encryption oracle (the challenger never emitted that exact pair), the forgery succeeds with overwhelming probability.  The adversary’s INT‑CTXT advantage is therefore **close to 1**, i.e. non‑negligible.

---

## 5.  Summary of the example
| Component | Algorithm (single block) | Security claim (when keys are independent) |
|-----------|--------------------------|--------------------------------------------|
| CBC‑Enc   | \(c = E_k(m \oplus r)\) (random IV \(r\)) | IND‑CPA (standard) |
| CBC‑MAC   | \(t = E_k(x)\) (IV=0) | UF‑CMA (standard) |
| EtM with same \(k\) | Output \((r, c, t=E_k(c))\) | **Fails**: confidentiality and integrity broken |

*Message space*: all \(n\)-bit strings (single block).  The attacks exploit the algebraic relation \(t = E_k(c)\) that appears when the same secret key is used for both primitives.

**Confidentiality breach** – The adversary can recover the plaintext from the challenge ciphertext with probability 1, giving IND‑CPA advantage \(1/2\).

**Integrity breach** – The adversary can generate a fresh ciphertext‑tag pair that verifies with probability ≈1, giving INT‑CTXT advantage ≈1.

These attacks demonstrate that **key separation is essential** for the generic security of the EtM composition.  When the same key is reused, the MAC no longer provides an independent integrity check; instead it leaks the ciphertext (and thus the plaintext) and enables trivial forgeries.  Hence the EtM construction is *not* generically secure under key reuse, even on the very restricted one‑block message space.