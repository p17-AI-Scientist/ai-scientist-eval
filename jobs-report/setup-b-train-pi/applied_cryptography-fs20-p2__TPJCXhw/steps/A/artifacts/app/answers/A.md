# Problem 2 – Authenticated Encryption

## Question A – IND‑CPA and INT‑CTXT security (4 points)

### 1. IND‑CPA (Indistinguishability under Chosen‑Plaintext Attack)

An **AE scheme** is a pair of probabilistic PPT algorithms \(\mathsf{Enc}_k\) and \(\mathsf{Dec}_k\) operating on a secret key \(k \gets \mathsf{KeyGen}(1^\lambda)\).  The IND‑CPA security notion is defined by the following game between a challenger \(\mathcal{C}\) and an adversary \(\mathcal{A}\):

```
Game IND‑CPA(λ)   (PPT A)
------------------------------
1. k ← KeyGen(1^λ)
2. b ← {0,1}   (hidden challenge bit)
3. A receives a left‑or‑right encryption oracle Enc_k^LR(·,·) defined as:
   Enc_k^LR(m0,m1):
       if |m0| ≠ |m1| then abort
       return Enc_k(m_b)   // encrypt the chosen challenge plaintext
4. A may make any polynomial number of adaptive queries to Enc_k^LR.
5. Eventually A outputs a bit b'.
6. The adversary wins iff b' = b.
```

* **Advantage:**
\[
\mathrm{Adv}^{\text{IND‑CPA}}_{\mathcal{A}}(λ) = \big|\Pr[\text{A wins}] - 1/2\big|.
\]
The probability is taken over the random key, the internal randomness of \(\mathsf{Enc}\), and any internal randomness of \(\mathcal{A}\).

* **Secure AE (IND‑CPA part):**
We say the encryption component of an AE scheme is IND‑CPA secure if for every *PPT* adversary \(\mathcal{A}\) there exists a negligible function \(\mu(·)\) such that
\[
\mathrm{Adv}^{\text{IND‑CPA}}_{\mathcal{A}}(λ) \le \mu(λ).
\]
In other words, any adversary that runs in time polynomial in the security parameter \(λ\) and makes a polynomial number of encryption queries cannot distinguish which of the two challenge messages was encrypted with advantage non‑negligible over random guessing.

---
### 2. INT‑CTXT (Integrity of Ciphertexts)

Integrity of ciphertexts (sometimes called **INT‑CTXT** or **INT‑CTXT‑A**) captures the intuition that an adversary who has seen valid ciphertexts cannot forge a new ciphertext that decrypts to a *meaningful* plaintext.

The game is defined as follows:

```
Game INT‑CTXT(λ)   (PPT A)
------------------------------
1. k ← KeyGen(1^λ)
2. A receives an encryption oracle Enc_k(·).
3. A may query Enc_k on any messages of its choice, receiving the corresponding ciphertexts.
4. Eventually A outputs a pair (c*, τ*) where c* is a ciphertext (including any authentication tag) that it has not obtained from the oracle.
5. The challenger runs Dec_k(c*)
   – If Dec_k(c*) ≠ ⊥ (i.e., the ciphertext is accepted) → A wins.
   – Otherwise → A loses.
```

* **Advantage:**
\[
\mathrm{Adv}^{\text{INT‑CTXT}}_{\mathcal{A}}(λ) = \Pr[\text{A wins the game}].
\]
Again the probability is over the random key, the randomness of the encryption oracle, and any internal randomness of \(\mathcal{A}\).

* **Secure AE (INT‑CTXT part):**
The ciphertext integrity of an AE scheme is secure if for every PPT adversary \(\mathcal{A}\) there exists a negligible function \(\mu(·)\) such that
\[
\mathrm{Adv}^{\text{INT‑CTXT}}_{\mathcal{A}}(λ) \le \mu(λ).
\]
Equivalently, no polynomial‑time adversary can produce a *fresh* ciphertext that decrypts to a valid plaintext with anything more than negligible probability.

---
### 3. Combining the two notions – security of an AE scheme

An **authenticated‑encryption** scheme \(\Pi = (\mathsf{KeyGen},\mathsf{Enc},\mathsf{Dec})\) is considered **secure** if it simultaneously satisfies:
1. **IND‑CPA** for the encryption algorithm (confidentiality), and
2. **INT‑CTXT** for the decryption algorithm (integrity).

Formally, we require that for every PPT adversary \(\mathcal{A}\) there exist negligible functions \(\mu_1,\mu_2\) such that
\[
\mathrm{Adv}^{\text{IND‑CPA}}_{\mathcal{A}}(λ) \le \mu_1(λ) \quad\text{and}\quad
\mathrm{Adv}^{\text{INT‑CTXT}}_{\mathcal{A}}(λ) \le \mu_2(λ).
\]
The *resources* (running time and number of oracle queries) of \(\mathcal{A}\) must be bounded by some polynomial in the security parameter \(λ\).  When both advantages are negligible, the scheme provides **authenticated encryption**: ciphertexts reveal no information about the plaintexts and cannot be forged without detection.

---
### 4. Diagrammatic view (optional)

```
IND‑CPA game                               INT‑CTXT game
----------------------------              ----------------------------
   Challenger                               Challenger
   (key k)                                   (key k)
        |                                        |
   b ← {0,1}                                 Enc_k(·) ↘
        |                                 A ↗   |
   A ↔ Enc_k^LR(·,·)                     (oracle)   |
        |                                        |
   A outputs b'                               A outputs (c*,τ*)
        |                                        |
   Win iff b'=b                               Win iff Dec_k(c*)≠⊥
```

These two games capture the two orthogonal security goals that together define an authenticated‑encryption scheme.
