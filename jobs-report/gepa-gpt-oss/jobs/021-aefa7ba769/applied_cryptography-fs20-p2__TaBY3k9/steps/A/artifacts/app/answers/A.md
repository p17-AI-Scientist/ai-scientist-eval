# Problem 2 – Question A (4 points)

**Authenticated Encryption (AE)** is required to provide both confidentiality and integrity.  The standard security definition for an AE scheme is the simultaneous satisfaction of two separate notions:

---

## 1. IND‑CPA (Indistinguishability under Chosen‑Plaintext Attack)

### Game
```
1. KeyGen(1^λ) → k.
2. The adversary 𝒜 receives oracle Enc_k(·).
3. 𝒜 may submit any number of pairs (m0,m1) of equal‑length plaintexts.
   For each pair the challenger flips a hidden bit b∈{0,1} and returns
   c = Enc_k(m_b).
4. After the query phase 𝒜 outputs a guess b'.
```
The experiment is denoted 𝔼^{ind‑cpa}_𝔈(𝒜).  The hidden bit *b* is fixed for the whole execution.

### Advantage
$$\operatorname{Adv}^{\text{ind‑cpa}}_{\mathcal{E}}(\mathcal{A}) =\big|\Pr[b' = b] - \tfrac12\big|.$$ 
A PPT adversary is said to have *negligible* advantage if the above quantity is negligible in the security parameter λ.

### Security requirement
An encryption scheme is **IND‑CPA secure** iff for every probabilistic polynomial‑time (PPT) adversary 𝒜 running in time poly(λ) and issuing at most poly(λ) encryption queries,
$$\operatorname{Adv}^{\text{ind‑cpa}}_{\mathcal{E}}(\mathcal{A}) \le \text{negl}(\lambda).$$
In words, no efficient adversary can distinguish which of the two chosen messages was encrypted with probability noticeably better than ½.

---

## 2. INT‑CTXT (Integrity of Ciphertexts)

### Game
```
1. KeyGen(1^λ) → k.
2. The adversary 𝒜 receives the encryption oracle Enc_k(·).
3. 𝒜 may obtain any number of genuine ciphertexts by querying Enc_k.
4. 𝒜 outputs a *target* ciphertext c*.
5. The challenger checks whether Dec_k(c*) ≠ ⊥ and whether c* was never returned by the encryption oracle.
   If both hold, the game outputs 1 (adversary wins); otherwise it outputs 0.
```
The experiment is written 𝔼^{int‑ctxt}_𝔈(𝒜).

### Advantage
$$\operatorname{Adv}^{\text{int‑ctxt}}_{\mathcal{E}}(\mathcal{A}) = \Pr[\text{game outputs }1].$$
Again, the adversary is PPT and may issue a polynomial number of encryption queries.

### Security requirement
The scheme has **INT‑CTXT security** iff for every PPT adversary 𝒜,
$$\operatorname{Adv}^{\text{int‑ctxt}}_{\mathcal{E}}(\mathcal{A}) \le \text{negl}(\lambda).$$
That is, no efficient adversary can produce a fresh (non‑oracle) ciphertext that decrypts to a valid plaintext with more than negligible probability.

---

## 3. Authenticated Encryption security
An AE scheme 𝔈 is considered **secure** when it satisfies **both** properties simultaneously:
* it is IND‑CPA secure (confidentiality), and
* it is INT‑CTXT secure (integrity).
Formally, for every PPT adversary 𝒜, the advantages for the two games are bounded by negligible functions in the security parameter λ.  The resource bound (time, number of queries) is the same for both games – typically polynomial in λ – reflecting the realistic capabilities of an attacker.

---

*The definitions above follow the standard textbook formulation (e.g., Bellare‑Namprempre, 2000) and are sufficient for the exam answer.*