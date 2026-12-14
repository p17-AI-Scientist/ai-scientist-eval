# Question C – Generic Security of the E&M Composition (2 points)

## 1. What *generic security* means

In the exam we are asked to compose a symmetric encryption scheme \(\Pi_E\) (which is IND‑CPA secure) and a MAC scheme \(\Pi_M\) (which is UF‑CMA).  *Generic security* of a composition \(\mathcal{C}(\Pi_E,\Pi_M)\) is the following statement:

> For **any** encryption algorithm that satisfies IND‑CPA and **any** MAC algorithm that satisfies UF‑CMA, the constructed scheme \(\mathcal{C}\) is an **authenticated‑encryption (AE)** scheme, i.e. it satisfies both IND‑CPA (or IND‑CCA) confidentiality and INT‑CTXT integrity.

No extra structural assumptions about the concrete encryption or MAC are allowed – the proof must be *generic*.

Formally, let \(\mathsf{Adv}^{\text{AE}}_{\mathcal{C}}(\mathcal{A})\) be the adversary’s advantage in the standard AE game (the sum of the IND‑CPA and INT‑CTXT advantages).  The composition is generically secure iff for every PPT adversary \(\mathcal{A}\)
\[\n\mathsf{Adv}^{\text{AE}}_{\mathcal{C}}(\mathcal{A}) \leq \text{negl}(\lambda)\n\]
where \(\lambda\) is the security parameter.

## 2. The Encrypt‑and‑MAC (E&M) construction

| Phase        | Operation |
|--------------|-----------|
| **Key gen.** | Choose independent keys \(k_E \gets \text{KGen}_E()\) and \(k_M \gets \text{KGen}_M()\). |
| **Enc**      | \(c \gets \text{Enc}_{k_E}(m)\); \(t \gets \text{Tag}_{k_M}(m)\); output \((c,t)\). |
| **Dec**      | \(m' \gets \text{Dec}_{k_E}(c)\); accept iff \(\text{Vfy}_{k_M}(m',t)=\text{accept}\), else output \(\perp\). |

The MAC authenticates the *plaintext* while the ciphertext provides confidentiality.  Verification is performed **after** decryption.

## 3. Counter‑example showing E&M is **not** generically secure

To disprove generic security it suffices to exhibit **one** IND‑CPA encryption scheme and **one** UF‑CMA MAC such that the E&M composition fails the AE security definition.

### 3.1 A malleable IND‑CPA encryption scheme
Consider the following deterministic encryption algorithm (key‑less for simplicity, which is allowed because IND‑CPA only requires that ciphertexts hide the plaintext):

*Encryption* \(\text{Enc}(m)\):
1. Sample a random string \(r\) of the same length as \(m\).
2. Output the pair \((r,\, r \oplus m)\).

*Decryption* \(\text{Dec}((r, x))\): return \(r \oplus x\).

This construction is a textbook one‑time‑pad with the random pad transmitted in the clear.  It is **IND‑CPA**: the random pad masks the plaintext perfectly, so any two messages are indistinguishable to a PPT adversary.

However the scheme is *highly malleable*: for any \(\Delta\) the adversary can transform a ciphertext \((r, x)\) into \((r\oplus\Delta, x\oplus\Delta)\).  Decryption of the modified ciphertext yields the **same** plaintext \(m\), because
\[(r\oplus\Delta) \oplus (x\oplus\Delta) = r \oplus x = m.\]
Thus the adversary can produce a fresh ciphertext that decrypts to a previously encrypted message.

### 3.2 A UF‑CMA MAC
Take any standard strongly unforgeable MAC, e.g. HMAC‑SHA256 with a secret key.  By definition no PPT adversary can output a new valid tag for a message it has not seen before.

### 3.3 Attack on the E&M composition
The adversary interacts with the E&M construction as follows:
1. **Query** the encryption oracle on a chosen plaintext \(m\).  It receives \((c, t)\) where \(c = (r, r\oplus m)\) and \(t = \text{Tag}_{k_M}(m)\).
2. **Malleate** the ciphertext: pick any non‑zero \(\Delta\) and compute
   \[c' = (r\oplus\Delta, (r\oplus m)\oplus\Delta).\]
   By the property above, \(\text{Dec}_{k_E}(c') = m\).
3. Output the pair \((c', t)\) as a *forgery*.

The pair \((c', t)\) is **fresh** because \(c' \neq c\) (the attacker altered the ciphertext).  During verification the decryption step yields \(m\) and the MAC verification succeeds because the tag \(t\) is a valid tag for \(m\).  Consequently the attacker wins the INT‑CTXT game with non‑negligible probability (in fact, probability 1).

Since the underlying MAC is UF‑CMA, the attacker never forged a new MAC tag; the attack exploits only the malleability of the encryption scheme.  Therefore the E&M composition does **not** achieve generic AE security: the security proof that works for *any* IND‑CPA encryption cannot go through because there exist IND‑CPA schemes that break the INT‑CTXT property of the composed scheme.

## 4. Conclusion
*Generic security* means that the composition inherits AE security solely from IND‑CPA encryption and UF‑CMA MAC.  The Encrypt‑and‑MAC (E&M) construction fails this requirement: a simple IND‑CPA‑secure but malleable encryption scheme together with a strong MAC yields a scheme that can be forged, as demonstrated above.  Hence E&M is **not** generically secure, unlike the Encrypt‑then‑MAC (EtM) construction which does enjoy generic security.
