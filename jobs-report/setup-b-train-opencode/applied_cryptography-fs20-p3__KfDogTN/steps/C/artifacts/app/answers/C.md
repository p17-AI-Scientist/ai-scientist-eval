# Problem 3 – Applied Cryptography

## Question C (2 points)

**Why a deterministic encryption algorithm cannot be IND‑CCA secure.**

---

### Determinism implies lack of indistinguishability

Let \(\mathsf{Enc}_{\mathsf{pk}}\) be deterministic, i.e. for every public key \(\mathsf{pk}\) and every message \(m\) the value
\[c = \mathsf{Enc}_{\mathsf{pk}}(m)\]
is uniquely determined (no randomness is used).  Consequently the mapping
\[m \mapsto c\]
is a *function* rather than a many‑to‑one relation.

Consider the IND‑CCA game.  After the challenger sends the public key, the adversary can simply compute the ciphertext of one of its challenge messages on its own, because it knows the public key and the encryption algorithm is deterministic:
\[c_0 = \mathsf{Enc}_{\mathsf{pk}}(m_0),\qquad c_1 = \mathsf{Enc}_{\mathsf{pk}}(m_1).\]
The challenger later returns a challenge ciphertext \(c^* = \mathsf{Enc}_{\mathsf{pk}}(m_b)\) for a hidden bit \(b\).  The adversary now compares \(c^*\) with the two values it computed.  Since the encryption is deterministic, exactly one equality holds:
\[c^* = c_b\quad\text{and}\quad c^* \neq c_{1-b}.\]
Thus the adversary can recover \(b\) with probability 1, giving advantage \(1\), which is far larger than any negligible \(\epsilon\).

Even if the scheme forbids the adversary from querying the encryption oracle (some formulations of IND‑CCA do allow it, but the adversary still has direct access to the public key and the deterministic encryption algorithm, so it can compute the ciphertext itself), the attack works without any oracle queries.  Therefore a deterministic public‑key encryption scheme fails the IND‑CCA definition already at the CPA level.

---

### Connection to the CCA setting

IND‑CCA is strictly stronger than IND‑CPA.  If a scheme cannot achieve IND‑CPA (which is the case for any deterministic encryption, because the adversary can distinguish encryptions of any two messages by the same offline computation), it certainly cannot satisfy the stronger IND‑CCA requirement.  Moreover, in the CCA game the adversary is additionally allowed to obtain decryptions of *any* ciphertexts of its choice (except the challenge ciphertext).  This extra power does not help the adversary; the simple offline comparison already breaks the scheme.

---

**Conclusion:**  Deterministic encryption leaks the exact ciphertext‑to‑plaintext relation, enabling an adversary to distinguish encryptions of chosen messages with certainty.  Hence a PKE scheme whose encryption algorithm is deterministic cannot be IND‑CCA secure.
