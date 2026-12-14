# Earlier parts of this exam question

This question has earlier parts, already answered. The parts below were judged relevant to the part you are answering now. Each gives that part's question and the answer that was submitted for it. The problem setup they establish applies to your part too. Earlier parts not shown were judged irrelevant; do not assume they did not exist.

## Earlier part 1

You are taking a written university "Applied Cryptography" exam.

# Problem 2 (25 points)

## Problem context

This question concerns Authenticated Encryption (AE) and the use of generic composition to achieve it.

## Question A (4 points)

Security for AE schemes is defined in terms of the combination of two security notions: indistinguishability under chosen plaintext attacks (IND-CPA security) and integrity of ciphertexts (INT-CTXT security). Give definitions of these two security notions, using diagrams to illustrate your answer if you wish. In each case, define the adversary’s advantage, and state what it means for an AE scheme to be secure in terms of the resources consumed by the adversary.

## How to submit

Write your complete answer to `/app/answers/A.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 1

# Problem 2 – Question A (4 points)

## Authenticated Encryption (AE)
An **AE scheme** consists of three efficient algorithms 
\(\mathsf{KeyGen}, \mathsf{Enc}, \mathsf{Dec}\) operating on a shared secret key \(K\).  For a plaintext \(M\) and optional associated data \(AD\) the encryption algorithm returns a ciphertext \(C\):
\[ (C) \leftarrow \mathsf{Enc}_K(M,AD) \]
Decryption checks the integrity of both \(C\) and \(AD\) and either outputs the original message or a special failure symbol \(\perp\):
\[ M \;\text{or}\; \perp \;\leftarrow\; \mathsf{Dec}_K(C,AD).

AE security is defined as the conjunction of two independent notions:
* **IND‑CPA** (indistinguishability under chosen‑plaintext attack) – confidentiality.
* **INT‑CTXT** (integrity of ciphertexts) – authenticity.

Below we give the standard games, the adversary’s advantage, and the meaning of “secure’’.

---

## 1. IND‑CPA Security
### Game description
The IND‑CPA game is a *left‑or‑right* indistinguishability experiment between a challenger **C** and an adversary **A**.

```
1. K ← KeyGen()
2. A receives K (or a public description of the scheme) and may issue any number of encryption queries:
      (M0,M1,AD) ↦ C ← Enc_K(Mb,AD)
   where b ∈ {0,1} is a secret bit fixed for the whole game.
3. After the query phase, A outputs a guess bit b' .
4. A wins if b' = b.
```
*The adversary is *stateful* and polynomial‑time; it can adaptively choose messages and associated data for each query.*

### Advantage
The IND‑CPA advantage of **A** is
\[
\operatorname{Adv}^{\text{IND‑CPA}}_{\Pi}(A) \,=\, \big| \Pr[\text{A wins}] - 1/2 \big|.
\]
The probability is taken over the random key, the challenger’s random choices, and any internal randomness of **A**.

### Security notion
A scheme \(\Pi\) is **IND‑CPA secure** if for every probabilistic polynomial‑time (PPT) adversary \(A\) there exists a negligible function \(\mathsf{negl}(\cdot)\) such that
\[
\operatorname{Adv}^{\text{IND‑CPA}}_{\Pi}(A) \leq \mathsf{negl}(\lambda),
\]
where \(\lambda\) is the security parameter (bit‑length of the key).  In words: any efficient adversary’s advantage over random guessing is negligible.

---

## 2. INT‑CTXT Security
### Game description
The integrity (or *ciphertext authenticity*) game is a *forge* experiment.

```
1. K ← KeyGen()
2. A receives K (or a public description) and may issue encryption queries:
      (M,AD) ↦ C ← Enc_K(M,AD)
3. After the query phase, A outputs a pair (C*,AD*) as its *forgery*.
4. A wins if Dec_K(C*,AD*) ≠ ⊥ AND (C*,AD*) was never output by the encryption oracle.
```
The adversary never sees the decryption oracle; it only tries to craft a fresh ciphertext that decrypts to a valid message.

### Advantage
The INT‑CTXT advantage is simply the success probability of the forgery:
\[
\operatorname{Adv}^{\text{INT‑CTXT}}_{\Pi}(A) \;=\; \Pr[\text{A wins the forge game}].
\]

### Security notion
A scheme \(\Pi\) provides **INT‑CTXT security** if for every PPT adversary \(A\) there exists a negligible function \(\mathsf{negl}\) such that
\[
\operatorname{Adv}^{\text{INT‑CTXT}}_{\Pi}(A) \leq \mathsf{negl}(\lambda).
\]
Thus no efficient adversary can produce a new valid ciphertext with non‑negligible probability.

---

## 3. Security of an Authenticated‑Encryption Scheme
An AE scheme is considered **secure** when it simultaneously satisfies both notions:
* it is IND‑CPA secure (confidentiality), and
* it is INT‑CTXT secure (authenticity).
Formally, for every PPT adversary \(A\) that is given the same computational resources (time, memory, and number of oracle queries) as defined by the two games, we require
\[
\operatorname{Adv}^{\text{IND‑CPA}}_{\Pi}(A) + \operatorname{Adv}^{\text{INT‑CTXT}}_{\Pi}(A) \leq \mathsf{negl}(\lambda).
\]
If the sum of the two advantages is negligible, the scheme guarantees that an adversary cannot both learn information about the plaintext **and** forge a valid ciphertext, even when allocating its entire computational budget to the harder of the two tasks.

---

### Diagram (textual)
```
IND‑CPA Game:                     INT‑CTXT Game:
-----------------               -----------------
Challenger:                     Challenger:
  K ← KeyGen()                    K ← KeyGen()
  b ← {0,1}                       (no b)
  A ↔ Enc_K(·,·)  (queries)        A ↔ Enc_K(·,·)  (queries)
  A outputs b'                     A outputs (C*,AD*)
  Win if b' = b                    Win if Dec_K(C*,AD*) ≠ ⊥
                                   and (C*,AD*) fresh
```
---

**In summary**, IND‑CPA protects the *secrecy* of the encrypted data, while INT‑CTXT protects the *integrity* of the ciphertexts.  An AE construction is deemed secure when any polynomial‑time adversary, given the same amount of time, memory, and oracle‑query budget, can achieve only negligible advantage in either game.
