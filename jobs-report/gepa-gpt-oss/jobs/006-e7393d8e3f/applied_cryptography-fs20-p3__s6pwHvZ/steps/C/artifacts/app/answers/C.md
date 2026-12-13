# Problem 3 – Question C

**Why a deterministic encryption algorithm cannot achieve IND‑CCA security**

---

Let \(\Pi=(\mathsf{KGen},\mathsf{Enc},\mathsf{Dec})\) be a public‑key encryption scheme whose encryption algorithm \(\mathsf{Enc}\) is *deterministic*: for a fixed public key \(\mathsf{pk}\) and a message \(m\) the ciphertext \(c\) is uniquely determined,
\[\mathsf{Enc}(\mathsf{pk},m) = c \quad\text{(no randomness).}\]

Consider the IND‑CCA game.  After the challenger gives the adversary \(\mathcal{A}\) the public key, the adversary may submit two equal‑length challenge messages \(m_0,m_1\).  The challenger selects a random bit \(b\in\{0,1\}\) and returns the challenge ciphertext
\[c^{*}=\mathsf{Enc}(\mathsf{pk},m_b).\]
Because \(\mathsf{Enc}\) is deterministic, \(c^{*}\) is exactly the *canonical* ciphertext of \(m_b\) under \(\mathsf{pk}\).  The adversary can simply compute the ciphertexts of both challenge messages itself (the public key is known and no secret randomness is required):
\[c_0 = \mathsf{Enc}(\mathsf{pk},m_0),\qquad c_1 = \mathsf{Enc}(\mathsf{pk},m_1).\]
Since encryption is deterministic, one of these two values must equal the challenge ciphertext \(c^{*}\).  The adversary now outputs
\[b' = \begin{cases}0 &\text{if }c^{*}=c_0,\\ 1 &\text{if }c^{*}=c_1.\end{cases}\]
The probability that \(b'=b\) is therefore **1**, giving the adversary advantage
\[\mathrm{Adv}^{\text{IND‑CCA}}_{\Pi}(\mathcal{A}) = |1-\tfrac12| = \tfrac12,\]
which is non‑negligible for any security parameter.  Consequently the scheme fails the IND‑CCA definition.

The same argument works even if the adversary is restricted from using a decryption oracle: the deterministic nature alone already leaks enough information to distinguish the challenge ciphertext.  Hence a PKE scheme with a deterministic encryption algorithm can never be IND‑CCA (or even IND‑CPA) secure.

---

*End of answer.*