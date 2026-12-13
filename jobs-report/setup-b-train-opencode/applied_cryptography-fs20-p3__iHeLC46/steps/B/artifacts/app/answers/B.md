# Problem 3 – Applied Cryptography

## Question B (4 points)

### IND‑CCA security – definition via a game

Let \(\Pi = (\mathsf{KGen},\mathsf{Enc},\mathsf{Dec})\) be a public‑key encryption scheme.  The standard security notion is *indistinguishability under a chosen‑ciphertext attack* (IND‑CCA).  The definition is given by a two‑party game between a challenger \(\mathcal{C}\) and an adversary \(\mathcal{A}\).  The adversary is a probabilistic polynomial‑time (PPT) algorithm that may interact with the challenger in three phases.

1. **Key generation** – The challenger runs \( (pk,sk) \gets \mathsf{KGen}(1^{\lambda}) \) and gives the public key \(pk\) to \(\mathcal{A}\).

2. **Phase 1 (adaptive decryption queries)** – \(\mathcal{A}\) may issue at most \(q_{d}\) *decryption* queries.  Each query is a ciphertext \(c\).  The challenger answers with \(\mathsf{Dec}_{sk}(c)\) unless the ciphertext is the *challenge ciphertext* (which does not exist yet).  The total running time of \(\mathcal{A}\) in this phase, together with all other phases, is bounded by \(t\).

3. **Challenge** – \(\mathcal{A}\) outputs two equal‑length plaintexts \(m_{0}, m_{1} \in \mathcal{M}\).  The challenger flips a secret bit \(b \leftarrow \{0,1\}\) and encrypts \(c^{*} \gets \mathsf{Enc}_{pk}(m_{b}; r)\) using fresh randomness \(r\).  It returns the challenge ciphertext \(c^{*}\) to \(\mathcal{A}\).

4. **Phase 2 (further decryption queries)** – The adversary continues to issue decryption queries, again respecting the total limit of \(q_{d}\) queries overall.  It is *not* allowed to query the challenger with \(c^{*}\) (or any ciphertext that is trivially related to \(c^{*}\) such as a re‑encryption of the same plaintext under the same randomness).  The challenger answers all other queries as in Phase 1.

5. **Guess** – Finally, \(\mathcal{A}\) outputs a bit \(b'\).  The adversary *wins* the game if \(b' = b\).

The *advantage* of \(\mathcal{A}\) in this game is
\[
\mathrm{Adv}^{\mathrm{IND\text{-}CCA}}_{\Pi}(\mathcal{A}) 
   \;=\; \big| \Pr[b' = b] - \tfrac{1}{2} \big|,
\]
where the probability is over the randomness of \(\mathsf{KGen},\mathsf{Enc},\mathsf{Dec}\) and the internal randomness of \(\mathcal{A}\).

---

### \((q_{d}, t, \epsilon)\)‑security

A PKE scheme \(\Pi\) is said to be **\((q_{d}, t, \epsilon)\)-IND‑CCA secure** if for every PPT adversary \(\mathcal{A}\) that makes at most \(q_{d}\) decryption queries and runs in time at most \(t\) the following holds:
\[
\mathrm{Adv}^{\mathrm{IND\text{-}CCA}}_{\Pi}(\mathcal{A}) \le \epsilon.
\]
In other words, no efficient adversary with the given computational budget \(t\) and decryption‑query budget \(q_{d}\) can distinguish the encryption of the two challenge messages with probability noticeably better than random guessing; the best possible advantage is bounded by the negligible value \(\epsilon\).  When \(\epsilon\) is a negligible function of the security parameter \(\lambda\), we say the scheme is *asymptotically* IND‑CCA secure.

---

### Why IND‑CCA matters in practice

* **Resilience to active attackers.**  In many realistic settings an attacker can intercept a ciphertext and feed it to a decryption oracle (e.g., by sending malformed messages to a server that automatically decrypts them).  IND‑CCA guarantees that even with such *chosen‑ciphertext* capabilities the attacker learns essentially no information about the underlying plaintext.

* **Prevention of classic attacks.**  Early RSA‑PKCS#1 v1.5 encryption was vulnerable to *Bleichenbacher’s padding oracle attack*, which exploits a decryption oracle to recover plaintexts.  Schemes that are only IND‑CPA (indistinguishability under chosen‑plaintext attack) are insufficient to stop this attack; IND‑CCA eliminates the attack surface.

* **Composability.**  Many higher‑level protocols (e.g., hybrid encryption, key‑exchange, digital signatures combined with encryption) rely on the underlying encryption primitive being IND‑CCA secure.  This property ensures that the security proof of the protocol remains valid when the primitive is used as a black box.

* **Real‑world standards.**  Modern standards such as RSA‑OAEP, the Cramer‑Shoup encryption scheme, and schemes built from the Decisional Diffie‑Hellman assumption are explicitly required to achieve IND‑CCA.  Deployments that ignore this requirement risk subtle implementation‑level leaks that can lead to key compromise.

Hence, IND‑CCA security is the *gold‑standard* for public‑key encryption: it models the strongest realistic adversarial capabilities and, when satisfied, provides confidence that ciphertexts cannot be leveraged to reveal any information about the encrypted messages, even in an active network environment.
