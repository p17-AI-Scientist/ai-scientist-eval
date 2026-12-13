# Problem 3 – Question B

**IND‑CCA security (indistinguishability under chosen‑ciphertext attack)**

---

## 1. Security game definition
The standard IND‑CCA game is played between a **challenger** \(C\) and an **adversary** \(\mathcal{A}\).  Let the public‑key encryption scheme be \(\Pi = (\text{KGen},\text{Enc},\text{Dec})\).

1. **Key generation** – \(C\) runs \(\text{KGen}(1^{\lambda})\) to obtain a key pair \((pk,sk)\).  It gives \(pk\) to \(\mathcal{A}\) and keeps \(sk\) secret.

2. **Phase 1 (decryption queries)** – \(\mathcal{A}\) may adaptively query a decryption oracle up to \(q_{d}\) times.  For each query it provides a ciphertext \(c_i\) and receives \(\text{Dec}(sk,c_i)\).  The adversary is not allowed to query the oracle on the (future) challenge ciphertext.

3. **Challenge** – \(\mathcal{A}\) outputs two equal‑length messages \(m_0,m_1 \in \mathcal{M}\).  \(C\) chooses a random bit \(b\leftarrow\{0,1\}\) and computes the challenge ciphertext

   \[\tilde{c}=\text{Enc}(pk,m_b)\]

   It returns \(\tilde{c}\) to \(\mathcal{A}\).

4. **Phase 2 (decryption queries)** – \(\mathcal{A}\) may continue to query the decryption oracle on any ciphertext **except** \(\tilde{c}\) (or any trivial modification that would trivially reveal \(b\)).  The total number of decryption queries over both phases must stay ≤ \(q_{d}\).

5. **Guess** – \(\mathcal{A}\) outputs a bit \(b'\).  It wins the game if \(b' = b\).

The **advantage** of \(\mathcal{A}\) is

\[\text{Adv}^{\text{IND‑CCA}}_{\Pi}(\mathcal{A}) = \big|\Pr[ b' = b ] - \tfrac{1}{2}\big|\]

where the probability is taken over the randomness of \(\text{KGen}\), \(\text{Enc}\), and any internal randomness of \(\mathcal{A}\).

---

## 2. $(q_d, t, \epsilon)$‑security
A scheme \(\Pi\) is said to be **$(q_d, t, \epsilon)$‑secure** with respect to IND‑CCA if for **every** probabilistic polynomial‑time adversary \(\mathcal{A}\) that

* runs in time at most \(t\), and
* makes at most \(q_{d}\) decryption‑oracle queries during the entire game,

the advantage satisfies

\[\text{Adv}^{\text{IND‑CCA}}_{\Pi}(\mathcal{A}) \le \epsilon.\]

In other words, no efficient adversary that is allowed a bounded number \(q_{d}\) of adaptive decryption queries can distinguish which of the two challenge messages was encrypted with probability noticeably better than random guessing; the “noticeable” threshold is the negligible value \(\epsilon\).

---

## 3. Why IND‑CCA matters in practice
* **Resistance to active attacks.**  In many real‑world protocols an attacker can obtain ciphertexts and submit them to a decryption service (e.g., a PKI server, a TLS endpoint, or a hardware security module).  IND‑CCA guarantees that even with such chosen‑ciphertext capability the attacker learns essentially no information about the underlying plaintext.
* **Prevention of malleability‑based attacks.**  Schemes that are only IND‑CPA secure (secure against chosen‑plaintext attacks) are often malleable: an adversary can transform a ciphertext into a related one and infer relations between plaintexts.  IND‑CCA eliminates this risk because the decryption oracle cannot be abused to test hypotheses about the challenge ciphertext.
* **Composability.**  Many higher‑level cryptographic constructions (e.g., hybrid encryption, sign‑then‑encrypt, key‑encapsulation mechanisms) require the underlying PKE primitive to be IND‑CCA secure; otherwise the composition may inherit vulnerabilities.
* **Standard compliance.**  Modern standards such as RSA‑OAEP, RSA‑PSS, and CCA‑secure KEMs (e.g., KEM‑TLS, NIST‑KEMs) explicitly require IND‑CCA security, reflecting its importance for real‑world confidentiality and integrity guarantees.

Thus, IND‑CCA is the gold‑standard notion for public‑key encryption: it captures the strongest feasible security guarantee against active adversaries while remaining achievable with concrete schemes.

---

*The answer above defines the IND‑CCA game, formalises the $(q_d, t, \epsilon)$‑security notion, and explains its practical relevance.*