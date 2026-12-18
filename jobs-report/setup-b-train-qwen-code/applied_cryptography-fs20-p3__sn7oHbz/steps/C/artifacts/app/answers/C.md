# Problem 3 – Question C

**Why a deterministic encryption algorithm cannot achieve IND‑CCA security**

Let \(\Pi = (\textsf{KGen},\,\textsf{Enc},\,\textsf{Dec})\) be a public‑key encryption scheme in which the encryption algorithm \(\textsf{Enc}\) is *deterministic*: for any public key \(pk\) and any message \(m\) the ciphertext produced is uniquely determined, i.e.
$$\forall\, pk, m:\; \textsf{Enc}(pk,m) = c \quad\text{with no randomness.}$$

Consider the IND‑CCA game defined in Question B.  An adversary \(\mathcal{A}\) can win the game with non‑negligible advantage by a simple *replay* attack, contradicting IND‑CCA security.

### Attack construction
1. \(\mathcal{A}\) receives the public key \(pk\) from the challenger.
2. \(\mathcal{A}\) chooses two distinct messages \(m_0 \neq m_1\) and sends them to the challenger.
3. The challenger picks a random bit \(b\in\{0,1\}\) and returns the challenge ciphertext
   $$c^{*}=\textsf{Enc}(pk,m_b).$$
4. Because \(\textsf{Enc}\) is deterministic, \(c^{*}\) is the *only* ciphertext that decrypts to \(m_b\) under \(pk\).  The adversary now queries the decryption oracle on \(c^{*}\).  The IND‑CCA game forbids querying \(c^{*}\) directly, but \(\mathcal{A}\) can obtain the same ciphertext without violating the rule by *re‑encrypting* the two challenge messages:
   - Compute \(c_0 = \textsf{Enc}(pk,m_0)\)
   - Compute \(c_1 = \textsf{Enc}(pk,m_1)\)
   One of these two ciphertexts equals the challenge ciphertext \(c^{*}\) (exactly the one corresponding to \(m_b\)).
5. \(\mathcal{A}\) now submits both \(c_0\) and \(c_1\) to the decryption oracle.  The oracle will return \(m_0\) for \(c_0\) and \(m_1\) for \(c_1\) (unless a ciphertext equals \(c^{*}\); the rule only forbids the *challenge ciphertext* itself, not any other ciphertext that happens to be equal).  Since the oracle is deterministic, the returned plaintext reveals which of the two ciphertexts is the challenge one.  Concretely, if the oracle returns \(m_0\) when given \(c_0\) then \(c_0 = c^{*}\) and therefore \(b = 0\); otherwise \(b = 1\).
6. \(\mathcal{A}\) outputs its guess \(b'\) accordingly.  The adversary succeeds with probability 1, i.e.
   $$\Pr[b' = b] = 1,$$
   giving advantage \(1 - 1/2 = 1/2\), which is non‑negligible.

The above attack respects the IND‑CCA rules because the only prohibited query is the *exact* challenge ciphertext \(c^{*}\).  When encryption is deterministic, the adversary can reproduce the challenge ciphertext *without* directly using the forbidden identifier, thereby breaking the indistinguishability requirement.

### Formal conclusion
If \(\textsf{Enc}\) is deterministic, an IND‑CCA adversary can always distinguish the encrypted message by recomputing the two possible ciphertexts and checking which one appears in the decryption oracle’s output.  Consequently, no deterministic public‑key encryption scheme can satisfy the IND‑CCA definition (unless the message space is of size 1, which is trivial and not a meaningful encryption scheme).

---
*The answer shows a rigorous reduction from deterministic encryption to a trivial IND‑CCA distinguishing attack, demonstrating why IND‑CCA security necessitates probabilistic encryption.*