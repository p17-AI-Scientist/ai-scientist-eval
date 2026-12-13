# Problem 3 – Question B

**Indistinguishability under Chosen‑Ciphertext Attack (IND‑CCA)**

---

### Security game definition

Let \(\Pi = (\text{KGen},\,\text{Enc},\,\text{Dec})\) be a public‑key encryption (PKE) scheme.  An adversary \(\mathcal{A}\) interacts with a challenger \(\mathcal{C}\) in the following game, which is parameterised by a query bound \(q_{d}\) (the maximum number of decryption queries the adversary may issue) and a running‑time bound \(t\).

1. **Key generation**
   \[ (\mathsf{pk},\mathsf{sk}) \leftarrow \text{KGen}(1^{\lambda}) \]
   The challenger sends the public key \(\mathsf{pk}\) to \(\mathcal{A}\).

2. **Decryption‑oracle phase (pre‑challenge)**
   \(\mathcal{A}\) may adaptively query a *decryption oracle* up to \(q_{d}\) times.  For each query ciphertext \(c\) the challenger replies with
   \[ \text{Dec}(\mathsf{sk},c). \]
   The adversary is **not** allowed to query the oracle on the challenge ciphertext that will be issued later (this is enforced by the game definition).

3. **Challenge phase**
   \(\mathcal{A}\) outputs two equal‑length messages \(m_{0}, m_{1} \in \mathcal{M}\).
   The challenger selects a random bit \(b \in \{0,1\}\) and returns the *challenge ciphertext*
   \[ c^{*} \leftarrow \text{Enc}(\mathsf{pk}, m_{b}). \]
   From now on the adversary is **forbidden** to query the decryption oracle on \(c^{*}\) (and on any ciphertext that would trivially reveal \(b\), e.g., ciphertexts that are ciphertext‑equivalent to \(c^{*}\)).

4. **Decryption‑oracle phase (post‑challenge)**
   The adversary may continue to ask at most \(q_{d}\) additional decryption queries, again never on \(c^{*}\) or its equivalents.

5. **Guess**
   Finally \(\mathcal{A}\) outputs a guess \(b' \in \{0,1\}\).  The adversary *wins* the game if \(b' = b\).

---

### Advantage and \((q_{d}, t, \epsilon)\)-security

The **advantage** of \(\mathcal{A}\) in this game is
\[
\operatorname{Adv}^{\text{IND‑CCA}}_{\Pi}(\mathcal{A}) \;=\; \big|\Pr[ b' = b ] - \tfrac{1}{2}\big|,
\]
where the probability is taken over the random choices of the challenger (key generation, the challenge bit, any internal randomness of \(\text{Enc}\)) and any internal randomness of \(\mathcal{A}\).

We say that \(\Pi\) is **\((q_{d}, t, \epsilon)\)-IND‑CCA secure** if for every probabilistic polynomial‑time adversary \(\mathcal{A}\) that runs in time at most \(t\) and makes at most \(q_{d}\) decryption queries (combined pre‑ and post‑challenge), the advantage satisfies
\[
\operatorname{Adv}^{\text{IND‑CCA}}_{\Pi}(\mathcal{A}) \leq \epsilon.
\]
In other words, no efficient adversary with the allowed number of decryption queries can distinguish which of the two challenge messages was encrypted with probability significantly better than random guessing (the excess probability is bounded by \(\epsilon\)).

---

### Why IND‑CCA is important in practice

1. **Robustness against active attacks** – In many real‑world settings the attacker can obtain ciphertexts and submit them to a decryption oracle (e.g., a server that decrypts received messages).  IND‑CCA guarantees that even when the attacker can adaptively request decryptions of *any* ciphertext except the challenge, the encryption still hides the plaintext.

2. **Prevention of malleability attacks** – A scheme that is only IND‑CPA secure may be *malleable*: an adversary can transform a ciphertext into a related ciphertext whose plaintext is predictably related to the original one.  Such malleability often enables chosen‑ciphertext attacks.  IND‑CCA security rules out this class of attacks, ensuring that ciphertexts cannot be meaningfully altered.

3. **Compatibility with higher‑level protocols** – Modern protocols (TLS, PGP, S/MIME, etc.) rely on encryption primitives that remain secure even when the attacker can request decryption of malformed or previously seen ciphertexts.  IND‑CCA is the minimal security notion required for *authenticated* encryption (when combined with integrity) and for many constructions such as RSA‑OAEP, Cramer‑Shoup, or the Fujisaki‑Okamoto transform.

4. **Concrete security guarantees** – The parameters \((q_{d}, t, \epsilon)\) give a quantitative measure: a system designer can choose key sizes such that the bound \(\epsilon\) is negligible for the expected number of decryption queries and for the computational resources an attacker might possess.  This enables concrete risk assessment and parameter selection.

---

**In summary**, IND‑CCA defines a game where an adversary, even with adaptive access to a decryption oracle, cannot distinguish which of two chosen messages was encrypted.  A PKE scheme that is \((q_{d}, t, \epsilon)\)-secure provides strong guarantees against realistic active attacks, making it suitable for deployment in real‑world cryptographic protocols.