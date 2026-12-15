# Problem 3 – Question B

**Indistinguishability under Chosen‑Ciphertext Attack (IND‑CCA)**

---

### 1. The IND‑CCA security game
The game is played between a *challenger* \(\mathcal{C}\) and an *adversary* \(\mathcal{A}\).  The public‑key encryption scheme is a triple of probabilistic‑polynomial‑time algorithms \((\mathsf{KGen},\mathsf{Enc},\mathsf{Dec})\).  The game proceeds as follows.

1. **Setup** – \(\mathcal{C}\) runs key generation on the security parameter \(\lambda\):
   $$ (pk,sk) \gets \mathsf{KGen}(1^{\lambda}). $$
   The public key \(pk\) is given to \(\mathcal{A}\); the secret key \(sk\) remains hidden.

2. **Phase 1 – Adaptive decryption queries** – \(\mathcal{A}\) may ask at most \(q_d\) decryption queries.  For each query a ciphertext \(c_i\) is submitted and the challenger returns
   $$ a_i \gets \mathsf{Dec}(sk,c_i). $$
   Queries are adaptive: the next query may depend on previous answers.

3. **Challenge** – \(\mathcal{A}\) outputs two equal‑length messages \(m_0,m_1 \in \mathcal{M}\).  The challenger flips a fair bit \(b \gets \{0,1\}\) and encrypts the selected message with fresh randomness (or fresh padding):
   $$ c^* \gets \mathsf{Enc}(pk, m_b). $$
   The challenge ciphertext \(c^*\) is sent to \(\mathcal{A}\).

4. **Phase 2 – Further decryption queries** – \(\mathcal{A}\) may continue to query the decryption oracle, still respecting the overall bound \(q_d\).  The only restriction is that \(\mathcal{A}\) is *not* allowed to request the decryption of the challenge ciphertext \(c^*\) (or any ciphertext that is trivially related to it, e.g. a ciphertext that encrypts \(m_0\) or \(m_1\) with the same randomness).  If such a query is made, the challenger returns the special symbol \(\bot\).

5. **Guess** – \(\mathcal{A}\) finally outputs a bit \(\hat b \in \{0,1\}\).

The **advantage** of \(\mathcal{A}\) in this game is
$$
\operatorname{Adv}^{\text{IND‑CCA}}_{\mathsf{PKE}}(\mathcal{A}) \;=\; \big| \Pr[\hat b = b] - \tfrac12 \big|,
$$
where the probability is taken over the randomness of \(\mathsf{KGen}\), the randomness used by \(\mathsf{Enc}\) (including any padding) and any internal randomness of \(\mathcal{A}\).

---

### 2. \((q_d, t, \epsilon)\)-security
A public‑key encryption scheme is said to be **\((q_d, t, \epsilon)\)-IND‑CCA‑secure** if for every probabilistic polynomial‑time adversary \(\mathcal{A}\) that:
- makes at most \(q_d\) decryption‑oracle queries,
- runs in time at most \(t\) (including the time spent on the queries themselves),

its advantage is bounded by \(\epsilon\):
$$
\forall \mathcal{A} \text{ with } \text{queries}(\mathcal{A}) \le q_d \text{ and } \text{time}(\mathcal{A}) \le t:\qquad
\operatorname{Adv}^{\text{IND‑CCA}}_{\mathsf{PKE}}(\mathcal{A}) \le \epsilon.
$$
In other words, even an adversary that can adaptively decrypt up to \(q_d\) ciphertexts and that runs for \(t\) steps cannot distinguish which of the two challenge messages was encrypted with probability noticeably better than random guessing, the gap being at most \(\epsilon\).  Typically \(\epsilon\) is required to be a *negligible* function of the security parameter \(\lambda\).

---

### 3. Why IND‑CCA matters in practice
1. **Realistic attacker model** – In many applications the attacker can obtain valid ciphertexts (e.g., intercepted traffic, stored encrypted emails) and may even be able to get the decryption of chosen ciphertexts, for instance by submitting maliciously crafted ciphertexts to a decryption oracle (a server that decrypts user‑provided data).  IND‑CCA captures exactly this capability, whereas weaker notions such as IND‑CPA assume the adversary never sees a decryption oracle.

2. **Malleability resistance** – IND‑CCA security implies *non‑malleability*: from a ciphertext \(c\) the attacker cannot construct a different ciphertext \(c'\) such that the plaintexts are meaningfully related (e.g., the same amount in a payment protocol).  This prevents a range of attacks like the classic RSA‑PKCS#1 v1.5 *padding oracle* attacks that break confidentiality despite IND‑CPA security.

3. **Secure composition** – Many higher‑level protocols (key‑exchange, hybrid encryption, digital signatures with encryption, CCA‑secure key encapsulation mechanisms) rely on an underlying PKE primitive that is IND‑CCA.  If the primitive were only IND‑CPA, the composed protocol could inherit malleability or replay vulnerabilities.

4. **Industry standards** – Modern standards (e.g., RSA‑OAEP, PKCS#1 v2.2, Elliptic‑Curve Integrated Encryption Scheme) are designed to achieve IND‑CCA.  Deploying a scheme that does not meet this standard would be considered insecure by best‑practice guidelines and could expose sensitive data to practical attacks.

Hence, IND‑CCA is the de‑facto security benchmark for public‑key encryption: it models the strongest realistic attack that an adversary can mount while still allowing the scheme to be used efficiently, and it guarantees that confidentiality is preserved even when decryption services are exposed to the attacker.
