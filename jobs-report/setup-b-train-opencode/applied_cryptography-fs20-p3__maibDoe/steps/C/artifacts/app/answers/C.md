# Problem 3 – Question C

**Why a deterministic encryption algorithm cannot achieve IND‑CCA security**

Let \(\Pi = (\mathsf{KGen},\mathsf{Enc},\mathsf{Dec})\) be a public‑key encryption scheme whose encryption algorithm \(\mathsf{Enc}\) is *deterministic*: for a given public key \(pk\) and a plaintext \(m\) there is a unique ciphertext \(c = \mathsf{Enc}(pk,m)\).  Assume the scheme is otherwise correct.

---

### Attack against IND‑CCA
Consider the IND‑CCA security game defined in Question B.  The adversary \(\mathcal{A}\) proceeds as follows:

1. **Setup.**  The challenger runs \(\mathsf{KGen}(1^{\lambda})\) and sends the public key \(pk\) to \(\mathcal{A}\).
2. **Phase 1.**  \(\mathcal{A}\) makes **no** decryption queries (or any bounded number; they are irrelevant for the argument).
3. **Challenge.**  \(\mathcal{A}\) chooses two *distinct* messages \(m_0, m_1\) of equal length and submits them to the challenger.
4. The challenger flips a fair bit \(b\in\{0,1\}\) and returns the challenge ciphertext
   \[ c^* = \mathsf{Enc}(pk, m_b). \]
5. **Distinguishing step.**  Because \(\mathsf{Enc}\) is deterministic, \(\mathcal{A}\) can simply compute the encryptions of the two candidate messages itself:
   \[ c_0 = \mathsf{Enc}(pk, m_0), \qquad c_1 = \mathsf{Enc}(pk, m_1). \]
   By correctness of the scheme these computations are well‑defined and equal to the ciphertext that the challenger would have produced for the respective messages.
6. **Guess.**  \(\mathcal{A}\) compares \(c^*\) with \(c_0\) and \(c_1\).  Exactly one of the equalities holds:
   \[ c^* = c_0 \iff b = 0, \qquad c^* = c_1 \iff b = 1. \]
   Hence \(\mathcal{A}\) can output \(\hat b = 0\) if \(c^* = c_0\) and \(\hat b = 1\) otherwise.

The adversary succeeds with probability 1, i.e.
\[ \Pr[\hat b = b] = 1, \]
so its IND‑CCA advantage is
\[ \operatorname{Adv}^{\text{IND‑CCA}}_{\Pi}(\mathcal{A}) = \big|1 - \tfrac12\big| = \tfrac12, \]
which is non‑negligible (indeed maximal).

---

### Conclusion
Because a deterministic encryption algorithm leaks the exact ciphertext that corresponds to a given plaintext, an adversary can always test which of the two challenge messages was encrypted.  This yields a trivial distinguishing attack that breaks the IND‑CCA game with overwhelming advantage.  Therefore **any public‑key encryption scheme whose encryption function is deterministic cannot be IND‑CCA secure**.  Randomisation (e.g., padding schemes such as OAEP) is a necessary ingredient for achieving the strongest standard notion of confidentiality.
