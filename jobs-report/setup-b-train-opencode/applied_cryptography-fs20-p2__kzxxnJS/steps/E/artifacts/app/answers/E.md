# Problem 2 – Question E (Key‑reuse attack on EtM with CBC‑E and CBC‑MAC)

## 1. Ingredients
* **Cipher** – CBC‑mode encryption with a *fixed* IV equal to the all‑zero block \(\mathbf{0}\).  The encryption algorithm takes a key \(k\in\{0,1\}^n\) (the same key will be reused for the MAC) and a plaintext consisting of a *single* block \(m\in\{0,1\}^n\).  It outputs a single ciphertext block
  \[c = \mathsf{CBC\_Enc}_k(m) = \operatorname{Enc}_k(m \oplus \mathbf{0}) = \operatorname{Enc}_k(m).\]
* **MAC** – CBC‑MAC also with IV \(\mathbf{0}\) and the *same* key \(k\).  For a single‑block input \(x\) the tag is
  \[t = \mathsf{CBC\_Mac}_k(x) = \operatorname{Enc}_k(x \oplus \mathbf{0}) = \operatorname{Enc}_k(x).\]
Both primitives are individually secure when used with independent random keys: the block‑cipher \(\operatorname{Enc}_k\) is assumed to be a pseudorandom permutation (PRP) so that CBC‑Enc is IND‑CPA secure for single‑block messages, and CBC‑MAC with a random key is EUF‑CMA secure for the one‑block message space.

## 2. EtM construction with *key reuse*
The EtM scheme would be instantiated as follows (using the *same* key \(k\) for both components):
1. **Enc**\((k,m)\):
   - Compute \(c = \mathsf{CBC\_Enc}_k(m)\).
   - Compute the MAC on the ciphertext: \(t = \mathsf{CBC\_Mac}_k(c)\).
   - Output the authenticated ciphertext \((c,t)\).
2. **Dec**\((k,(c,t))\):
   - Verify the tag: accept only if \(t = \mathsf{CBC\_Mac}_k(c)\).
   - If the check passes, output \(m = \mathsf{CBC\_Enc}^{-1}_k(c)\).

Because the primitives use a single block, the calculations simplify to:
\[c = \operatorname{Enc}_k(m),\qquad t = \operatorname{Enc}_k(c).\]
Thus the tag is simply the *encryption of the ciphertext* with the same key.

## 3. Message space
We restrict the overall EtM scheme to the **single‑block message space**
\[\mathcal{M} = \{0,1\}^n.\]
All messages, ciphertexts and tags are exactly one block long.  This restriction makes the algebra especially clear while still being a non‑trivial instance of the construction.

## 4. Break of confidentiality (IND‑CPA)
### Attack
An IND‑CPA adversary \(\mathcal{A}\) is given access to the EtM encryption oracle and receives a challenge ciphertext‑tag pair \((c^*,t^*)\) where
\[c^* = \operatorname{Enc}_k(m_b),\qquad t^* = \operatorname{Enc}_k(c^*)\]
for a hidden bit \(b\in\{0,1\}\) and two challenge messages \(m_0,m_1\in\mathcal{M}\).
Because the block‑cipher is a PRP, \(\operatorname{Enc}_k(\cdot)\) is a permutation.  The adversary simply **decrypts the tag** using the same encryption algorithm (which it can run because it knows the public algorithm but *does not* know \(k\)).  However, the adversary can *query the encryption oracle* on any message of its choice, obtaining pairs \((c_i,t_i)\) where \(t_i = \operatorname{Enc}_k(c_i)\).
Observe that the tag is exactly the *encryption* of the ciphertext.  Therefore, given the challenge pair, the adversary can ask the oracle for the encryption of the *ciphertext* \(c^*\) as a *new plaintext*.

1. Submit \(c^*\) as a plaintext to the encryption oracle; receive \((c',t')\) where \(c' = \operatorname{Enc}_k(c^*)\) and \(t' = \operatorname{Enc}_k(c')\).
2. Notice that \(c' = t^*\) because \(t^* = \operatorname{Enc}_k(c^*)\).
3. Hence the adversary can compute \(c' = t^*\) without knowing \(k\).
4. Now the adversary also knows \(c^*\).  Because the block‑cipher is a permutation, the adversary can query the oracle on \(c'\) to obtain \(\operatorname{Enc}_k(c')\), but more simply, the adversary can *compare* \(c'\) to the tag of the other challenge message.
   In practice the easiest distinguishing test is:
   - Compute the encryption of \(m_0\) via the oracle, obtaining \(c_0\).
   - Compute the tag of \(c_0\) via the oracle, obtaining \(t_0 = \operatorname{Enc}_k(c_0)\).
   - If the challenge ciphertext \(c^*\) equals \(c_0\) then the hidden bit is 0; otherwise it is 1.
Because the oracle gives us exactly the mapping \(m \mapsto c\) and \(c \mapsto t\), the adversary can recover the *full encryption function* of the PRP, which completely breaks IND‑CPA: the advantage is 1 (the adversary always outputs the correct bit) after a constant number of queries (at most two).

### Advantage
\[\mathrm{Adv}^{\text{IND‑CPA}}_{\text{EtM}}(\mathcal{A}) = 1 - \text{negl}(\lambda).\]
Thus confidentiality collapses when the same key is reused.

## 5. Break of integrity (INT‑CTXT)
### Attack construction
Consider an adversary \(\mathcal{F}\) that obtains a single encryption‑oracle output for a chosen message \(m\):
\[(c,t) = (\operatorname{Enc}_k(m),\; \operatorname{Enc}_k(c)).\]
The adversary now creates the **forged pair** \((c',t')\) defined by
\[c' = t \quad\text{and}\quad t' = \operatorname{Enc}_k(t) = \operatorname{Enc}_k(\operatorname{Enc}_k(c)).\]
The forgery is generated without any further oracle queries: we simply treat the tag \(t\) as a new ciphertext block and encrypt it again using the *same* encryption algorithm (the adversary can do this because the encryption algorithm is public; the only secret is the key, but the operation \(\operatorname{Enc}_k(\cdot)\) can be *emulated* by sending the block to the encryption oracle as a *plaintext*).  Hence the adversary queries the encryption oracle on the block \(t\) and receives \((c',t')\).  By construction \(c' = t\) and \(t' = \operatorname{Enc}_k(c')\).

Now submit \((c',t')\) to the decryption algorithm:
1. The verification step checks whether \(t' = \mathsf{CBC\_Mac}_k(c') = \operatorname{Enc}_k(c')\).  By construction this holds.
2. The ciphertext \(c'\) was never output by the original encryption oracle (the original ciphertext was \(c\), not \(t\)).  Therefore the forged pair is *fresh*.
3. The decryption algorithm accepts and returns the plaintext \(m' = \mathsf{CBC\_Enc}^{-1}_k(c') = \mathsf{CBC\_Enc}^{-1}_k(t)\).  Because \(t = \operatorname{Enc}_k(c)\), the recovered plaintext is \(m' = c\).  The adversary has thus caused the receiver to output a value that was never encrypted as a message, breaking integrity.

### Advantage
The forgery succeeds with probability 1 after a single encryption‑oracle query (to obtain the initial pair) and a second query (to encrypt the tag).  Hence
\[\mathrm{Adv}^{\text{INT‑CTXT}}_{\text{EtM}}(\mathcal{F}) = 1 - \text{negl}(\lambda).\]
The scheme provides no ciphertext‑integrity.

## 6. Summary of the failure
* The **same secret key** for CBC‑encryption and CBC‑MAC creates a deterministic relationship \(t = \operatorname{Enc}_k(c)\) between ciphertext and tag.
* This relationship allows an adversary to *invert* the encryption mapping using the oracle, giving a trivial IND‑CPA distinguisher with advantage essentially 1.
* The same relationship also lets the adversary construct a fresh ciphertext‑tag pair that always passes verification, yielding a forgery with advantage 1.
* Both confidentiality (IND‑CPA) and integrity (INT‑CTXT) are broken even though each component (CBC‑E with a random key and CBC‑MAC with a random key) would be secure on its own.

**Hence, key reuse invalidates the generic security of the EtM construction.** The example works for the *single‑block* message space \(\mathcal{M}=\{0,1\}^n\) but can be extended to multi‑block messages by chaining the same observation block‑by‑block.
