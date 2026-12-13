# Problem 3 – Question C (2 points)

**Why a deterministic encryption algorithm cannot be IND‑CCA secure**

A public‑key encryption scheme \(\Pi = (\mathsf{KGen},\mathsf{Enc},\mathsf{Dec})\) is IND‑CCA secure if no efficient adversary that can query a decryption oracle (subject to the usual restriction of not asking for the challenge ciphertext) can distinguish which of two chosen plaintexts was encrypted as the challenge ciphertext with non‑negligible advantage.

Assume, for contradiction, that \(\mathsf{Enc}\) is *deterministic*: for a given public key \(pk\) and a given message \(m\) it always returns the same ciphertext \(c = \mathsf{Enc}(pk,m)\).  The following simple adversary breaks IND‑CCA:

1. **Setup.** The challenger runs \( (pk,sk) \gets \mathsf{KGen}(1^{\lambda}) \) and gives \(pk\) to the adversary.
2. **Stage 1 – Decryption queries.** The adversary chooses two distinct messages \(m_0,m_1\) (e.g., any two different plaintexts of the allowed length) and asks the decryption oracle for the ciphertexts of both messages.  Because encryption is deterministic, the challenger can compute
   \[ c_0 = \mathsf{Enc}(pk,m_0),\qquad c_1 = \mathsf{Enc}(pk,m_1). \]
   The adversary receives \(c_0\) and \(c_1\) (the challenger may answer by simply encrypting the messages, which is allowed because encryption is public‑key and deterministic).
3. **Challenge.** The adversary submits the same pair \((m_0,m_1)\) to the challenge phase.  The challenger picks a random bit \(b\) and returns the *challenge ciphertext* \(c^{*}=\mathsf{Enc}(pk,m_b)\).
4. **Distinguishing.** Since encryption is deterministic, \(c^{*}\) must be exactly equal to either \(c_0\) or \(c_1\).  The adversary simply checks which of the two previously obtained ciphertexts matches \(c^{*}\) and outputs the corresponding bit \(b'\).
5. **Success probability.** The adversary wins with probability 1, i.e.,
   \[ \Pr[b' = b] = 1 \quad\Rightarrow\quad \operatorname{Adv}^{\text{IND‑CCA}}_{\Pi}(\mathcal{A}) = \tfrac12 .\]
   This advantage is non‑negligible for any security parameter, contradicting IND‑CCA security.

The core reason is that deterministic encryption leaks *equality* of plaintexts: an adversary who ever sees the ciphertext of a particular message can recognise that same message whenever it appears again, even in the challenge.  IND‑CCA (as well as the weaker IND‑CPA) requires *semantic security*, which demands that ciphertexts reveal no information about the underlying plaintext beyond its length.  Determinism violates this requirement, so no deterministic public‑key encryption scheme can satisfy IND‑CCA.

---
*The argument above shows rigorously that any deterministic `Enc` algorithm enables an adversary to break indistinguishability under chosen‑ciphertext attack, therefore such a scheme cannot be IND‑CCA secure.*