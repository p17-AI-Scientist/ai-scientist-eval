# Problem 2 – Question A

**Authenticated Encryption (AE)** is required to provide both confidentiality and integrity.  In the standard model an AE scheme \(\Pi = (\mathsf{KeyGen}, \mathsf{Enc}, \mathsf{Dec})\) is said to be secure iff it satisfies **indistinguishability under chosen‑plaintext attack (IND‑CPA)** *and* **integrity of ciphertexts (INT‑CTXT)**.  Below are the formal games that capture each notion, the definition of the adversary’s advantage, and the meaning of *secure* in terms of the adversary’s resources.

---

## 1. IND‑CPA (Indistinguishability under Chosen‑Plaintext Attack)

### Game description
The IND‑CPA security experiment \(\mathsf{Exp}^{\text{ind\_cpa}}_{\Pi}(\mathcal{A})\) is a two‑stage game between a challenger and an adversary \(\mathcal{A}\):

1. **Key generation** – The challenger runs \(sk \gets \mathsf{KeyGen}(1^{\lambda})\) (and, for a public‑key variant, also outputs the public key) and gives the key material (or public parameters) to \(\mathcal{A}\).
2. **Query phase** – \(\mathcal{A}\) may adaptively query an *encryption oracle* \(\mathcal{O}_{\text{enc}}(\cdot)\). For any plaintext \(m\) it receives a ciphertext \(c = \mathsf{Enc}_{sk}(m)\).  The oracle never rejects.
3. **Challenge phase** – \(\mathcal{A}\) outputs two *equal‑length* plaintexts \(m_0,m_1\).  The challenger flips a fair random bit \(b \gets \{0,1\}\) and returns the *challenge ciphertext*
   \[c^* \gets \mathsf{Enc}_{sk}(m_b).\]
4. **Post‑challenge query phase** – \(\mathcal{A}\) may continue to query the encryption oracle, but it is not allowed to query a decryption oracle (if the scheme provides one) on \(c^*\).
5. **Guess** – Finally \(\mathcal{A}\) outputs a bit \(b'\) as its guess of \(b\).

The experiment outputs **1** if \(b' = b\) and **0** otherwise.

### Adversary’s advantage
The IND‑CPA advantage of \(\mathcal{A}\) against \(\Pi\) is defined as
\[\Adv^{\text{ind\_cpa}}_{\Pi}(\mathcal{A}) \;=\; \big|\Pr[\mathsf{Exp}^{\text{ind\_cpa}}_{\Pi}(\mathcal{A}) = 1] - \tfrac{1}{2}\big|.\]
Intuitively it measures how much better \(\mathcal{A}\) can distinguish which of the two challenge messages was encrypted compared to random guessing.

### Security requirement
We say that \(\Pi\) is **IND‑CPA secure** if for every probabilistic polynomial‑time (PPT) adversary \(\mathcal{A}\) that makes at most \(q(\lambda)\) encryption queries, the advantage is negligible in the security parameter \(\lambda\):
\[\Adv^{\text{ind\_cpa}}_{\Pi}(\mathcal{A}) \leq \mathsf{negl}(\lambda).\]
Thus any feasible adversary (polynomial‑time, polynomially many queries) gains only a negligible advantage.

---

## 2. INT‑CTXT (Integrity of Ciphertexts)

### Game description
The INT‑CTXT security experiment \(\mathsf{Exp}^{\text{int\_ctxt}}_{\Pi}(\mathcal{A})\) captures the impossibility of forging a valid ciphertext that the decryption algorithm accepts but was not produced by the legitimate encryption oracle.

1. **Key generation** – As before the challenger runs \(sk \gets \mathsf{KeyGen}(1^{\lambda})\) and gives any public information to \(\mathcal{A}\).
2. **Encryption oracle** – \(\mathcal{A}\) may adaptively query an encryption oracle \(\mathcal{O}_{\text{enc}}\) on any plaintext of its choice and receive the corresponding ciphertexts.
3. **Forgery phase** – After the query phase ends, \(\mathcal{A}\) outputs a *candidate ciphertext* \(c^*\).
4. **Verification** – The challenger runs \(m^* \gets \mathsf{Dec}_{sk}(c^*)\).  The experiment outputs **1** (a successful forgery) iff
   - \(m^* \neq \bot\) (i.e., decryption does **not** reject), and
   - \(c^*\) was never returned by the encryption oracle during the query phase.
   Otherwise the output is **0**.

### Adversary’s advantage
The INT‑CTXT advantage of \(\mathcal{A}\) is
\[\Adv^{\text{int\_ctxt}}_{\Pi}(\mathcal{A}) \;=\; \Pr[\mathsf{Exp}^{\text{int\_ctxt}}_{\Pi}(\mathcal{A}) = 1].\]
It is simply the probability that the adversary manages to produce a new, accepted ciphertext.

### Security requirement
Scheme \(\Pi\) has **INT‑CTXT security** if for every PPT adversary \(\mathcal{A}\) that makes at most \(q(\lambda)\) encryption queries, the forging probability is negligible:
\[\Adv^{\text{int\_ctxt}}_{\Pi}(\mathcal{A}) \leq \mathsf{negl}(\lambda).\]
In words, no feasible adversary can create a fresh ciphertext that decrypts to a valid plaintext with more than negligible probability.

---

## 3. AE security (combined definition)
An **authenticated‑encryption** scheme \(\Pi\) is considered secure (often denoted **IND‑CPA + INT‑CTXT**) when it simultaneously satisfies the two notions above.  Formally, for every PPT adversary \(\mathcal{A}\) that runs in time polynomial in \(\lambda\) and makes at most polynomially many encryption queries, both
\[\Adv^{\text{ind\_cpa}}_{\Pi}(\mathcal{A}) \leq \mathsf{negl}(\lambda)\quad\text{and}\quad\Adv^{\text{int\_ctxt}}_{\Pi}(\mathcal{A}) \leq \mathsf{negl}(\lambda)\]
hold.  Consequently, a feasible adversary obtains only negligible advantage in distinguishing ciphertexts **and** negligible probability of forging a fresh ciphertext.

---

### Diagrammatic summary (optional)
```
IND‑CPA game:          INT‑CTXT game:
   Challenger               Challenger
   ────────                 ────────
   KeyGen → k                KeyGen → k
   ↘                         ↘
   give k to A               give k to A
   ↘                         ↘
   A → enc‑oracle ↔          A → enc‑oracle ↔
   (queries)                 (queries)
   ↘                         ↘
   A outputs (m0,m1)         A outputs ciphertext c* 
   b←{0,1}                  ↘
   c* = Enc_k(m_b)          Dec_k(c*) = m* ?
   ↘                         ↘
   A guesses b'               success if m*≠⊥ and c* not from oracle
``` 

The definitions above are the standard textbook formulation used in modern cryptographic proofs and in the analysis of generic composition constructions (e.g., Encrypt‑then‑MAC).  An AE scheme that meets both definitions guarantees confidentiality *and* authenticity for all efficiently bounded adversaries.
