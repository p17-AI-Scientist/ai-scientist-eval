# Problem 3 – Question C

**Why a deterministic encryption algorithm cannot achieve IND‑CCA security**

---
### Deterministic encryption
In a public‑key encryption scheme the encryption algorithm \(\mathrm{Enc}_{\mathsf{pk}}\) is said to be *deterministic* if for every public key \(\mathsf{pk}\) and every message \(m\) the ciphertext produced is always the same, i.e.
\[
\mathrm{Enc}_{\mathsf{pk}}(m) = c\quad\text{with no randomness.}
\]
Thus the mapping \(m \mapsto c\) is a (partial) function.

---
### IND‑CCA security requirement
IND‑CCA security demands that no efficient adversary, even with adaptive access to a decryption oracle (except for the challenge ciphertext), can distinguish which of two chosen plaintexts \(m_0,m_1\) was encrypted as the challenge ciphertext \(c^*\).  Formally the adversary’s advantage must be negligible:
\[
\big|\Pr[\mathcal{A}\text{ outputs }b' = b] - 1/2\big| \le \text{negl}(\lambda).
\]
The adversary is allowed to submit *any* ciphertexts of its choice to the decryption oracle (as long as they are not the challenge ciphertext).

---
### Simple distinguishing attack against deterministic encryption
Because \(\mathrm{Enc}\) is deterministic, the adversary can compute the ciphertext of any message it wishes without interacting with the challenger.

1. **Setup** – The adversary receives the public key \(\mathsf{pk}\).
2. **Message selection** – It picks two distinct messages \(m_0 \neq m_1\) (both admissible in the message space).
3. **Pre‑computation** – The adversary computes
   \[c_0 = \mathrm{Enc}_{\mathsf{pk}}(m_0),\qquad c_1 = \mathrm{Enc}_{\mathsf{pk}}(m_1).\]
   Because the encryption is deterministic, these ciphertexts are *exactly* the ciphertexts that the challenger would produce if it encrypted \(m_0\) or \(m_1\).
4. **Challenge** – The challenger encrypts one of the two messages, producing \(c^* = \mathrm{Enc}_{\mathsf{pk}}(m_b)\) for a secret bit \(b\).
5. **Distinguishing** – The adversary simply checks whether \(c^* = c_0\) or \(c^* = c_1\).  Since the ciphertexts are unique, it outputs \(b' = 0\) if \(c^* = c_0\) and \(b' = 1\) otherwise.

Because the encryption is deterministic, the probability that the adversary guesses correctly is **exactly 1**:
\[
\Pr[b' = b] = 1,
\]
so the advantage is \(1 - 1/2 = 1/2\), which is *non‑negligible*.

The adversary never needed to call the decryption oracle; the attack works even against the weakest IND‑CCA game.  Consequently any deterministic PKE scheme fails the IND‑CCA definition.

---
### Intuition
IND‑CCA security (and the weaker IND‑CPA security) fundamentally relies on the ciphertexts being *randomised* so that the same plaintext can map to many indistinguishable ciphertexts.  Randomisation hides the relationship between plaintext and ciphertext from an attacker who can only observe ciphertexts.  With determinism this relationship is one‑to‑one, leaking the plaintext whenever the ciphertext is seen.

---
**Conclusion**
A public‑key encryption scheme whose encryption algorithm is deterministic cannot satisfy IND‑CCA security because an adversary can trivially compute the two possible challenge ciphertexts and identify the correct one with certainty, giving a non‑negligible distinguishing advantage.  Randomised encryption is therefore a necessary condition for IND‑CCA (and IND‑CPA) security.
