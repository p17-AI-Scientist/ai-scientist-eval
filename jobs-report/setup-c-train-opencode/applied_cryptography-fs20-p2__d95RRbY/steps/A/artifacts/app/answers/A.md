# Problem 2 – Question A (4 points)

## Authenticated Encryption (AE)
An **AE scheme** consists of three efficient algorithms \((\mathsf{KeyGen},\mathsf{Enc},\mathsf{Dec})\) operating on a shared secret key \(K\).  For a message \(M\) (and optional associated data \(AD\)) the encryption algorithm returns a ciphertext \(C\):

```
K ← KeyGen(1^λ)
C ← Enc_K(AD, M)
```

Decryption either returns the original message (and verifies the integrity of the ciphertext) or outputs a special symbol ⊥ indicating rejection:

```
M′ ← Dec_K(AD, C) ∈ {M, ⊥}
```

Security of an AE scheme is defined by the conjunction of two notions:

* **Indistinguishability under Chosen‑Plaintext Attack (IND‑CPA)** – confidentiality.
* **Integrity of Ciphertexts (INT‑CTXT)** – authenticity.

Below we give formal game‑based definitions, the adversary’s advantage, and what it means for an AE scheme to be secure with respect to the adversary’s resources.
---
## 1. IND‑CPA (Indistinguishability under Chosen‑Plaintext Attack)
### Game description
The standard IND‑CPA game for an AE scheme is played between a **challenger** \(\mathcal{C}\) and an **adversary** \(\mathcal{A}\):

1. **Key generation** – \(K \leftarrow \mathsf{KeyGen}(1^λ)\).
2. **Query phase** – \(\mathcal{A}\) may adaptively request encryptions of any pairs \((AD_i,M_i)\). The challenger returns \(C_i \leftarrow \mathsf{Enc}_K(AD_i,M_i)\).
3. **Challenge phase** – \(\mathcal{A}\) outputs two equal‑length messages \((M_0,M_1)\) together with associated data \(AD\). The challenger flips a fair secret bit \(b\in\{0,1\}\) and returns the challenge ciphertext
   \[ C^* \leftarrow \mathsf{Enc}_K(AD, M_b). \]
4. **Post‑challenge queries** – \(\mathcal{A}\) may continue to request encryptions of any new pairs \((AD',M')\) (but may **not** request the encryption of the challenge pair again).
5. **Guess** – \(\mathcal{A}\) outputs a bit \(b'\) as its guess of \(b\).

The view of the adversary consists of all ciphertexts it obtained and its own randomness.

### Advantage
The **IND‑CPA advantage** of \(\mathcal{A}\) is
\[
\mathrm{Adv}^{\text{IND‑CPA}}_{\Pi}(\mathcal{A}) 
   = \big| \Pr[ b' = b ] - 1/2 \big|.
\]
The probability is taken over the random key, the challenger’s coin flip \(b\), and the internal randomness of both parties.

### Security requirement
An AE scheme \(\Pi\) is **IND‑CPA secure** if for every probabilistic polynomial‑time (PPT) adversary \(\mathcal{A}\) that runs in time \(t\) and makes at most \(q\) encryption queries, the advantage is negligible in the security parameter \(λ\):
\[
\mathrm{Adv}^{\text{IND‑CPA}}_{\Pi}(\mathcal{A}) \leq \mathsf{negl}(λ).
\]
In exam wording we may state: *no efficient adversary with bounded runtime and a polynomial number of queries can win the game with non‑negligible probability.*
---
## 2. INT‑CTXT (Integrity of Ciphertexts)
### Game description
The integrity (or ciphertext authenticity) game, also called **INT‑CTXT**, is a “forge‑or‑detect” game:

1. **Key generation** – \(K \leftarrow \mathsf{KeyGen}(1^λ)\).
2. **Query phase** – The adversary \(\mathcal{A}\) may adaptively obtain ciphertexts for chosen pairs \((AD_i,M_i)\) by asking the challenger to compute \(C_i \leftarrow \mathsf{Enc}_K(AD_i,M_i)\).
3. **Forgery attempt** – After the query phase, \(\mathcal{A}\) outputs a pair \((AD^*, C^*)\).
4. **Check** – The challenger decrypts \(C^*\) using \(\mathsf{Dec}_K\). If the decryption yields a message \(M^*\neq \bot\) **and** \((AD^*,C^*)\) was **not** previously returned by the encryption oracle, the adversary **wins** (i.e., a successful forgery).

### Advantage
The **INT‑CTXT advantage** of \(\mathcal{A}\) is simply its success probability:
\[
\mathrm{Adv}^{\text{INT‑CTXT}}_{\Pi}(\mathcal{A}) = \Pr[\mathcal{A}\ \text{wins the game}].
\]

### Security requirement
\(\Pi\) provides **integrity of ciphertexts** if for every PPT adversary \(\mathcal{A}\) running in time \(t\) and issuing at most \(q\) encryption queries, the forgery advantage is negligible:
\[
\mathrm{Adv}^{\text{INT‑CTXT}}_{\Pi}(\mathcal{A}) \leq \mathsf{negl}(λ).
\]
Equivalently, no efficient adversary can produce a new valid ciphertext that decrypts to a message (rather than ⊥) without having previously seen that exact ciphertext from the encryption oracle.
---
## 3. Security of an AE Scheme (combined notion)
An AE scheme \(\Pi\) is **secure** iff it satisfies **both** properties:

* \(\Pi\) is IND‑CPA secure, and
* \(\Pi\) is INT‑CTXT secure.

Formally, for every PPT adversary \(\mathcal{A}\) that may be used in either game, the corresponding advantage is negligible in the security parameter.  When both conditions hold the scheme guarantees **confidentiality** (an adversary cannot distinguish encryptions of chosen messages) **and** **authenticity** (any accepted ciphertext must have been produced by the legitimate encryptor).

---
### Remarks on resources
* **Time** – The adversary is limited to polynomial time in \(λ\); i.e., there exists a polynomial \(p(·)\) such that the running time \(t \le p(λ)\).
* **Queries** – The number of encryption‑oracle queries \(q\) is also bounded by a polynomial in \(λ\).
* **Memory** – Implicitly bounded by polynomial time.

When these bounds hold and the advantage is negligible, the AE scheme is considered secure under the standard model.
