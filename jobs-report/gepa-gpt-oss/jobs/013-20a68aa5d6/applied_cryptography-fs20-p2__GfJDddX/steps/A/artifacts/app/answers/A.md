# Problem 2 – Question A (4 points)

## Authenticated Encryption (AE)
An **AE scheme** consists of three polynomial‑time algorithms \((\mathsf{KeyGen},\mathsf{Enc},\mathsf{Dec})\):

- \(\mathsf{KeyGen}(1^\lambda) \rightarrow k\) – on security parameter \(\lambda\) outputs a secret key \(k\).
- \(\mathsf{Enc}_k(m) \rightarrow c\) – on input key \(k\) and plaintext \(m\) returns a ciphertext \(c\).
- \(\mathsf{Dec}_k(c) \rightarrow m\) or \(\bot\) – on input \(k\) and ciphertext \(c\) returns either the original message or a special failure symbol \(\bot\).

An AE scheme is **secure** when it provides both:
1. **Indistinguishability under Chosen‑Plaintext Attack (IND‑CPA)** – the ciphertexts hide all information about the plaintext.
2. **Integrity of Ciphertexts (INT‑CTXT)** – an adversary cannot forge a ciphertext that decrypts to a valid message (other than those it queried).

Below we formalise each notion, give the adversary’s advantage, and state the overall security requirement.

---

## 1. IND‑CPA Security

### Game definition (IND‑CPA)
```
1. Challenger runs k ← KeyGen(1^λ).
2. Adversary A is given access to an encryption oracle Enc_k(·).
3. A selects two equal‑length messages m0, m1 and sends them to the challenger.
4. Challenger chooses a random bit b ← {0,1} and returns c* ← Enc_k(m_b).
5. A continues to query Enc_k(·) (but never on m0 or m1 again) and finally outputs a guess b' .
```
The interaction can be depicted as:

```
   A  ──Enc_k(·)──►  Challenger  ──Enc_k(·)──►  A
            (oracle)                     (challenge)
```

### Adversary’s advantage
The **IND‑CPA advantage** of a PPT adversary \(\mathcal{A}\) is
\[
\mathrm{Adv}^{\text{IND‑CPA}}_{\mathcal{A}}(\lambda)
=\big|\Pr[ b' = b ] - 1/2\big|.
\]
The probability is taken over the random key, the random challenge bit, and any randomness inside \(\mathcal{A}\) and the scheme.

### Security requirement
A scheme is **IND‑CPA secure** if for every probabilistic polynomial‑time (PPT) adversary \(\mathcal{A}\) there exists a negligible function \(\mathsf{negl}(\cdot)\) such that
\[
\mathrm{Adv}^{\text{IND‑CPA}}_{\mathcal{A}}(\lambda) \le \mathsf{negl}(\lambda).
\]
In other words, any PPT adversary’s advantage must be negligible as a function of the security parameter \(\lambda\).

---

## 2. INT‑CTXT Security (Ciphertext Integrity)

### Game definition (INT‑CTXT)
```
1. Challenger runs k ← KeyGen(1^λ).
2. Adversary A is given access to an encryption oracle Enc_k(·).
3. A may obtain any number of ciphertexts c_i = Enc_k(m_i) of its choice.
4. A outputs a fresh ciphertext \(c^*\) (i.e., \(c^*\) was never returned by the oracle).
5. Challenger computes m^* ← Dec_k(c^*) .
   • If m^* ≠ ⊥ then the game outputs 1 (adversary wins).
   • Otherwise the game outputs 0.
```
Diagrammatically:

```
   A  ──Enc_k(·)──►  Challenger  ──Dec_k(·)──►  A (output c*)
            (oracle)                     (verify integrity)
```

### Adversary’s advantage
The **INT‑CTXT advantage** of a PPT adversary \(\mathcal{A}\) is simply the success probability of the game:
\[
\mathrm{Adv}^{\text{INT‑CTXT}}_{\mathcal{A}}(\lambda) = \Pr[\text{game outputs 1}].
\]

### Security requirement
A scheme has **INT‑CTXT security** if for every PPT adversary \(\mathcal{A}\) there exists a negligible function \(\mathsf{negl}(\cdot)\) such that
\[
\mathrm{Adv}^{\text{INT‑CTXT}}_{\mathcal{A}}(\lambda) \le \mathsf{negl}(\lambda).
\]
Intuitively, no efficient adversary can create a new ciphertext that decrypts to a valid plaintext with non‑negligible probability.

---

## 3. Security of an Authenticated Encryption Scheme

An authenticated‑encryption scheme \(\Pi = (\mathsf{KeyGen},\mathsf{Enc},\mathsf{Dec})\) is **secure** (often abbreviated as *AE‑secure*) if it simultaneously satisfies:

1. **IND‑CPA** – the ciphertexts are indistinguishable under any PPT chosen‑plaintext attack, **and**
2. **INT‑CTXT** – no PPT adversary can forge a fresh ciphertext that decrypts to a non‑⊥ value.

Formally, for every PPT adversary \(\mathcal{A}\) that runs in time polynomial in \(\lambda\), both
\(
\mathrm{Adv}^{\text{IND‑CPA}}_{\mathcal{A}}(\lambda)\) and \(
\mathrm{Adv}^{\text{INT‑CTXT}}_{\mathcal{A}}(\lambda)\) are bounded by a negligible function of \(\lambda\).
Thus, any efficient adversary’s total advantage (the sum of the two) is also negligible.

---

### Remarks (exam style)
* The IND‑CPA game captures **confidentiality**; the adversary may only observe ciphertexts but never learns which of two chosen messages was encrypted.
* The INT‑CTXT game captures **integrity** (or authenticity); the adversary may obtain encryptions of arbitrary messages but must not be able to produce a *new* ciphertext that decrypts successfully.
* The two notions are independent: a scheme can be IND‑CPA secure but fail INT‑CTXT (e.g., a deterministic encryption), or the opposite (e.g., a MAC‑only construction).  Only the combination yields a full AE guarantee.
