# Problem 2 – Authenticated Encryption

## Question A – IND‑CPA and INT‑CTXT security (4 points)

An **authenticated‑encryption (AE) scheme** is a tuple of PPT algorithms \((\mathsf{KeyGen},\mathsf{Enc},\mathsf{Dec})\) where
- \(\mathsf{KeyGen}(1^\lambda)\) outputs a secret key \(k\),
- \(\mathsf{Enc}_k(m)\) takes a plaintext \(m\) (and possibly associated data \(ad\)) and returns a ciphertext \(c\),
- \(\mathsf{Dec}_k(c)\) returns either the original plaintext (and the associated data) or a special symbol \(\bot\) indicating rejection.

The security of an AE scheme is captured by **two** complementary notions:

---
### 1. Indistinguishability under Chosen‑Plaintext Attack (IND‑CPA)

The IND‑CPA game formalises confidentiality.  A PPT adversary \(\mathcal{A}\) interacts with a challenger as follows:

1. **Key generation.** The challenger runs \(k \gets \mathsf{KeyGen}(1^\lambda)\).
2. **Challenge phase.** \(\mathcal{A}\) outputs two equal‑length messages \(m_0,m_1\) (and optionally the same associated data \(ad\) for both).  The challenger flips a uniform bit \(b\in\{0,1\}\) and returns the challenge ciphertext
   \[c^* \gets \mathsf{Enc}_k(m_b)\] (or \(\mathsf{Enc}_k(ad,m_b)\) in the AD‑aware version).
3. **Guess.** \(\mathcal{A}\) may continue to query the encryption oracle on any messages *except* the challenge pair, and finally outputs a guess \(b'\).

The **advantage** of \(\mathcal{A}\) in the IND‑CPA game is
\[
\operatorname{Adv}^{\mathrm{ind	ext{-}cpa}}_{\mathcal{A}}(\lambda) =
\big|\Pr[b'=b] - \tfrac12\big|.
\]
If the advantage is negligible for every PPT adversary (i.e., for any polynomial \(p(\cdot)\) there exists \(N\) such that for all \(\lambda>N\), the advantage is \(< 1/p(\lambda)\)), the scheme is said to be **IND‑CPA secure**.

---
### 2. Ciphertext Integrity (INT‑CTXT)

The INT‑CTXT game captures authenticity and integrity of ciphertexts.  A PPT adversary \(\mathcal{F}\) interacts with a challenger as follows:

1. **Key generation.** The challenger draws \(k \gets \mathsf{KeyGen}(1^\lambda)\).
2. **Query phase.** \(\mathcal{F}\) may obtain *valid* ciphertexts by querying an encryption oracle on messages (and associated data) of its choice.  It receives the corresponding ciphertexts.
3. **Forgery attempt.** Eventually \(\mathcal{F}\) outputs a ciphertext \(c^{\dagger}\) (and possibly associated data \(ad^{\dagger}\)).
4. **Winning condition.** The adversary wins if
   - \(\mathsf{Dec}_k(c^{\dagger}) \neq \bot\) (i.e., the ciphertext is accepted), and
   - \(c^{\dagger}\) was **not** among the ciphertexts previously returned by the encryption oracle.

The **advantage** of \(\mathcal{F}\) in the INT‑CTXT game is simply the probability of winning:
\[
\operatorname{Adv}^{\mathrm{int	ext{-}ctxt}}_{\mathcal{F}}(\lambda) = \Pr[\mathcal{F}\text{ wins}].
\]
The scheme has **ciphertext integrity** if this advantage is negligible for every PPT adversary.

---
### 3. Security of an AE scheme

An AE scheme \(\Pi = (\mathsf{KeyGen},\mathsf{Enc},\mathsf{Dec})\) is **secure** if it satisfies both notions simultaneously:

- **Confidentiality:** for every PPT adversary \(\mathcal{A}\), \(\operatorname{Adv}^{\mathrm{ind	ext{-}cpa}}_{\mathcal{A}}(\lambda)\) is negligible;
- **Integrity:** for every PPT adversary \(\mathcal{F}\), \(\operatorname{Adv}^{\mathrm{int	ext{-}ctxt}}_{\mathcal{F}}(\lambda)\) is negligible.

In other words, any polynomial‑time attacker that runs in time \(t(\lambda)\) and makes at most \(q(\lambda)\) oracle queries cannot achieve a non‑negligible advantage in either game.  When both advantages are negligible, the AE scheme provides *authenticated encryption*: confidentiality of the plaintext and detection of any unauthorised modification of ciphertexts.

---
#### Diagrammatic view (optional)

```
IND‑CPA game                     INT‑CTXT game
-------------------            -------------------
Challenger                      Challenger
|                               |
|  k ← KeyGen()                 |  k ← KeyGen()
|                               |
|  A --> (m0,m1)                |  F --> (msg,ad) queries
|  b ← {0,1}                     |  ↕  (Encryption oracle)
|  c* ← Enc_k(m_b)               |  ↕ returns valid ct's
|  A <-- c*                     |  F --> c^† (forgery)
|  A --> b'                     |  if Dec_k(c^†)≠⊥ and c^† not seen ⇒ win
|  if b'=b then win            |  Adv = Pr[win]
|  Adv = |Pr[b'=b]−½|           |  Adv = Pr[win]
-------------------            -------------------
```

The definitions above are the standard textbook characterisation used in modern cryptography courses and for formal security proofs of AE constructions.
