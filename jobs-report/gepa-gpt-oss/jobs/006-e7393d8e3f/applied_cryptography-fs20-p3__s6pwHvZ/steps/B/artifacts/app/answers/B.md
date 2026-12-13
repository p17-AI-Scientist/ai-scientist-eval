# Problem 3 – Question B

**IND‑CCA security (Indistinguishability under Adaptive Chosen‑Ciphertext Attack)**

---

### 1. The IND‑CCA security game

The game is played between a *challenger* \(\mathcal{C}\) and an *adversary* \(\mathcal{A}\).  The public‑key encryption scheme is \(\Pi = (\mathsf{KGen},\mathsf{Enc},\mathsf{Dec})\).

| Phase | Interaction | What the adversary may do |
|-------|-------------|--------------------------|
| **Setup** | \( (\mathsf{pk},\mathsf{sk}) \leftarrow \mathsf{KGen}(1^{\lambda}) \)  \(\mathcal{C}\) sends \(\mathsf{pk}\) to \(\mathcal{A}\). | \(\mathcal{A}\) receives the public key. |
| **Decryption queries (pre‑challenge)** | \(\mathcal{A}\) may adaptively query a *decryption oracle* \(\mathcal{O}_{\mathsf{Dec}}(c)\) for any ciphertext \(c\) of its choice. The challenger returns \(m = \mathsf{Dec}(\mathsf{sk},c)\). | The adversary can obtain plaintexts for any ciphertextes **except** that in the standard definition it may query on *any* ciphertext (including those it will later use as challenge). |
| **Challenge** | \(\mathcal{A}\) outputs two equal‑length messages \(m_0,m_1 \in \mathcal{M}\). The challenger samples a random bit \(b \leftarrow \{0,1\}\) and returns the challenge ciphertext \(c^{*}=\mathsf{Enc}(\mathsf{pk},m_b)\). | The adversary receives a ciphertext that encrypts either \(m_0\) or \(m_1\), but does not know which. |
| **Decryption queries (post‑challenge)** | \(\mathcal{A}\) may continue to query the decryption oracle, **with the restriction** that it never asks for the decryption of the exact challenge ciphertext \(c^{*}\). Formally, for any query \(c\) it must hold \(c \neq c^{*}\). The challenger returns the corresponding plaintext. | This models an *adaptive* chosen‑ciphertext attack: the adversary can ask for decryptions of any other ciphertexts after seeing the challenge. |
| **Guess** | \(\mathcal{A}\) finally outputs a bit \(b'\). | |

The adversary **wins** the game if \(b' = b\). The *advantage* of \(\mathcal{A}\) is defined as
\[
\mathrm{Adv}^{\text{IND‑CCA}}_{\Pi}(\mathcal{A}) \;=\; \big|\Pr[ b' = b ] - \tfrac{1}{2} \big|.
\]
The probability is taken over the randomness of \(\mathsf{KGen}\), the encryption of the challenge, any internal randomness of \(\mathcal{A}\) and the random challenge bit \(b\).

---

### 2. \((q_{d}, t, \epsilon)\)-security

A PKE scheme \(\Pi\) is said to be **\((q_{d}, t, \epsilon)\)-IND‑CCA‑secure** if **every** probabilistic polynomial‑time adversary \(\mathcal{A}\) that
* runs in time at most \(t\) (including the time spent in the decryption oracle calls), and
* makes at most \(q_{d}\) decryption‑oracle queries (both before and after the challenge),
has advantage at most \(\epsilon\):
\[
\mathrm{Adv}^{\text{IND‑CCA}}_{\Pi}(\mathcal{A}) \le \epsilon.
\]
In other words, even an adversary that is given a limited amount of computational resources \(t\) and a bounded number \(q_{d}\) of decryption queries cannot distinguish the encryptions of two chosen messages with probability significantly better than random guessing, the gap being bounded by \(\epsilon\).

---

### 3. Why IND‑CCA is important in practice

1. **Realistic threat model** – In many real‑world protocols (e.g., TLS, email encryption) an attacker can obtain encryptions of chosen plaintexts *and* may be able to trick a legitimate receiver into decrypting ciphertexts of its own choosing (e.g., via malformed packets or error‑reporting side‑channels).  IND‑CCA captures exactly this adaptive capability.

2. **Prevention of malleability attacks** – A scheme that is only IND‑CPA secure (chosen‑plaintext) may be *malleable*: given a ciphertext \(c\) an adversary can produce a related ciphertext \(c'\) such that the corresponding plaintexts satisfy a known relation (e.g., adding a constant).  Such malleability often leads to powerful attacks (e.g., Bleichenbacher’s RSA‑PKCS#1 v1.5 padding oracle attack).  IND‑CCA security eliminates (or limits) this form of malleability because the adversary cannot learn any useful information from decryption queries, even adaptively.

3. **Composability** – Cryptographic protocols are frequently composed; a component that is IND‑CCA secure behaves like an *ideal* encryption box (a black‑box that reveals no information except that decryption of the challenge ciphertext yields the chosen message).  This strong guarantee simplifies security proofs of higher‑level constructions such as hybrid encryption, key‑exchange, or signatures‑for‑encryption schemes.

4. **Resistance to side‑channel / padding‑oracle attacks** – Many practical attacks arise from the ability to query a decryption oracle and learn whether a ciphertext is well‑formed (e.g., “valid padding?”).  IND‑CCA security requires that any such oracle, even if it leaks a single bit of information per query, does not help the adversary surpass the bound \(\epsilon\).

5. **Standard compliance** – Modern standards (e.g., RSA‑OAEP, RSA‑PKCS#1 v2.2, ECIES) explicitly mandate IND‑CCA security for public‑key encryption.  Deploying a scheme that fails this notion would be non‑compliant and potentially vulnerable.

---

### 4. Summary

*The IND‑CCA game* formalises an adversary that can request decryption of arbitrary ciphertexts (except the challenge) both before and after seeing the challenge ciphertext.  A scheme is \((q_{d}, t, \epsilon)\)-secure when any adversary limited to \(q_{d}\) decryption queries and running time \(t\) can achieve advantage at most \(\epsilon\).  This notion is essential because it models the strongest realistic attacks on public‑key encryption, forces schemes to be non‑malleable, and enables safe composition in larger cryptographic protocols.

---

*End of answer.*