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

## Earlier part 2

## Question B (6 points)

One way to build an AE scheme is to compose a symmetric encryption scheme and a MAC scheme. There are three options for doing so: EtM, MtE and E&M. Given a symmetric encryption scheme with algorithms (KGen$_E$, Enc, Dec) and a MAC scheme with algorithms (KGen$_M$, Tag, Vfy), describe each of these options.

## How to submit

Write your complete answer to `/app/answers/B.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 2

# Question B – Authenticated‑Encryption Composition (6 points)

We are given two independent symmetric primitives:

* **Encryption scheme**  \(\Pi_E = (\text{KGen}_E,\;\text{Enc},\;\text{Dec})\)
* **MAC scheme**         \(\Pi_M = (\text{KGen}_M,\;\text{Tag},\;\text{Vfy})\)

Both schemes are assumed to be *correct*: for any key \(k\) and any message \(m\) we have
\[ \text{Dec}_k(\text{Enc}_k(m)) = m \qquad\text{and}\qquad \text{Vfy}_k(m,\text{Tag}_k(m)) = \text{accept}. \]

The three standard generic compositions that turn \((\Pi_E,\Pi_M)\) into an **authenticated‑encryption (AE) scheme** are:

---

## 1. Encrypt‑then‑MAC (EtM)

| Phase | Operation |
|-------|-----------|
| **Key generation** | Generate independent keys
\[ k_E \leftarrow \text{KGen}_E(),\quad k_M \leftarrow \text{KGen}_M() \]
| **Encryption** | 1. Compute the ciphertext \(c = \text{Enc}_{k_E}(m)\).
2. Compute a tag over the *ciphertext* (and optionally associated data \(ad\))
   \[ t = \text{Tag}_{k_M}(c) \] (or \(t = \text{Tag}_{k_M}(c \| ad)\) ).
3. Output the pair \((c, t)\).
| **Decryption** | 1. Verify the tag first:
   \[ \text{Vfy}_{k_M}(c, t) = \text{accept}? \]
   If verification fails, output \(\perp\).
2. Otherwise decrypt:
   \[ m = \text{Dec}_{k_E}(c) \] and output \(m\).

**Rationale.**  The MAC authenticates the *ciphertext*, which is already the result of the confidentiality transformation.  Any modification of \(c\) is detected before the potentially dangerous decryption step, eliminating ciphertext‑malleability attacks.  If \(\Pi_E\) is IND‑CPA and \(\Pi_M\) is strongly unforgeable (UF‑CMA), the resulting construction is IND‑CCA and INT‑CTXT secure, i.e. a secure AE scheme.

---

## 2. MAC‑then‑Encrypt (MtE)

| Phase | Operation |
|-------|-----------|
| **Key generation** | Same as EtM: \(k_E \leftarrow \text{KGen}_E(),\; k_M \leftarrow \text{KGen}_M()\).
| **Encryption** | 1. Compute a MAC on the *plaintext* (and optional associated data \(ad\)):
   \[ t = \text{Tag}_{k_M}(m) \] (or \(t = \text{Tag}_{k_M}(m \| ad)\)).
2. Concatenate the message and the tag, then encrypt the whole string:
   \[ c = \text{Enc}_{k_E}(m \| t) \].
3. Output the ciphertext \(c\) alone (the tag is hidden inside).
| **Decryption** | 1. Decrypt the ciphertext:
   \[ m\|t = \text{Dec}_{k_E}(c) \].
2. Split the result into a candidate message \(m'\) and tag \(t'\).
3. Verify the tag with the MAC key:
   \[ \text{Vfy}_{k_M}(m', t') = \text{accept}? \]
   If verification succeeds output \(m'\), otherwise output \(\perp\).

**Rationale.**  The MAC protects the *plaintext* but is itself encrypted.  Correctness follows because decryption recovers exactly the original \((m,t)\).  However, security is weaker: an attacker who can modify the ciphertext may cause controlled changes in the decrypted plaintext before verification, potentially leading to *chosen‑ciphertext* attacks unless the encryption scheme is already CCA‑secure.  Consequently, MtE does **not** automatically yield a secure AE scheme from merely IND‑CPA encryption and a UF‑CMA MAC.

---

## 3. Encrypt‑and‑MAC (E&M)

| Phase | Operation |
|-------|-----------|
| **Key generation** | Independent keys as before: \(k_E \leftarrow \text{KGen}_E(),\; k_M \leftarrow \text{KGen}_M()\).
| **Encryption** | 1. Encrypt the plaintext:
   \[ c = \text{Enc}_{k_E}(m) \].
2. Compute a MAC *directly on the plaintext* (or on associated data):
   \[ t = \text{Tag}_{k_M}(m) \] (or \(t = \text{Tag}_{k_M}(m \| ad)\)).
3. Output the pair \((c, t)\).
| **Decryption** | 1. Decrypt the ciphertext to obtain a candidate message \(m' = \text{Dec}_{k_E}(c)\).
2. Verify the MAC on \(m'\):
   \[ \text{Vfy}_{k_M}(m', t) = \text{accept}? \]
   If verification passes output \(m'\); otherwise output \(\perp\).

**Rationale.**  The MAC authenticates the *plaintext* while the ciphertext provides confidentiality.  Because verification happens **after** decryption, the construction is vulnerable to the same type of malleability issues as MtE unless the encryption algorithm is already CCA‑secure.  When the encryption scheme is IND‑CCA (or an authenticated‑encryption scheme by itself) and the MAC is UF‑CMA, the E&M composition is secure, but the security guarantee does not follow from IND‑CPA alone.

---

## Summary of the three generic compositions

| Construction | What is MAC’ed? | Order of operations | Typical security guarantee (assuming only IND‑CPA encryption + UF‑CMA MAC) |
|--------------|----------------|--------------------|---------------------------------------------------|
| **EtM**      | Ciphertext (or ciphertext‖AD) | Encrypt → MAC | Provides IND‑CCA and INT‑CTXT, i.e. a *secure* AE scheme |
| **MtE**      | Plaintext (tag is encrypted) | MAC → Encrypt | Does **not** automatically give CCA security; can be broken with ciphertext‑malleability attacks |
| **E&M**      | Plaintext (tag sent separately) | Encrypt **and** MAC (parallel) | Same limitation as MtE – security depends on the encryption being already CCA‑secure |

All three constructions use *independent* keys \(k_E\) and \(k_M\); re‑using a key across the two primitives would invalidate the security proofs.

---

*The above description fully specifies the algorithms for each composition and explains why **Encrypt‑then‑MAC** is the preferred generic method for building a provably secure authenticated‑encryption scheme.*

## Earlier part 3

## Question C (2 points)

The E&M option is not *generically secure*. Explain what is meant by *generic security* in this context, and demonstrate that E&M does not achieve it.

## How to submit

Write your complete answer to `/app/answers/C.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 3

# Question C – Generic Security of the E&M Composition (2 points)

## 1. What *generic security* means

In the exam we are asked to compose a symmetric encryption scheme \(\Pi_E\) (which is IND‑CPA secure) and a MAC scheme \(\Pi_M\) (which is UF‑CMA).  *Generic security* of a composition \(\mathcal{C}(\Pi_E,\Pi_M)\) is the following statement:

> For **any** encryption algorithm that satisfies IND‑CPA and **any** MAC algorithm that satisfies UF‑CMA, the constructed scheme \(\mathcal{C}\) is an **authenticated‑encryption (AE)** scheme, i.e. it satisfies both IND‑CPA (or IND‑CCA) confidentiality and INT‑CTXT integrity.

No extra structural assumptions about the concrete encryption or MAC are allowed – the proof must be *generic*.

Formally, let \(\mathsf{Adv}^{\text{AE}}_{\mathcal{C}}(\mathcal{A})\) be the adversary’s advantage in the standard AE game (the sum of the IND‑CPA and INT‑CTXT advantages).  The composition is generically secure iff for every PPT adversary \(\mathcal{A}\)
\[\n\mathsf{Adv}^{\text{AE}}_{\mathcal{C}}(\mathcal{A}) \leq \text{negl}(\lambda)\n\]
where \(\lambda\) is the security parameter.

## 2. The Encrypt‑and‑MAC (E&M) construction

| Phase        | Operation |
|--------------|-----------|
| **Key gen.** | Choose independent keys \(k_E \gets \text{KGen}_E()\) and \(k_M \gets \text{KGen}_M()\). |
| **Enc**      | \(c \gets \text{Enc}_{k_E}(m)\); \(t \gets \text{Tag}_{k_M}(m)\); output \((c,t)\). |
| **Dec**      | \(m' \gets \text{Dec}_{k_E}(c)\); accept iff \(\text{Vfy}_{k_M}(m',t)=\text{accept}\), else output \(\perp\). |

The MAC authenticates the *plaintext* while the ciphertext provides confidentiality.  Verification is performed **after** decryption.

## 3. Counter‑example showing E&M is **not** generically secure

To disprove generic security it suffices to exhibit **one** IND‑CPA encryption scheme and **one** UF‑CMA MAC such that the E&M composition fails the AE security definition.

### 3.1 A malleable IND‑CPA encryption scheme
Consider the following deterministic encryption algorithm (key‑less for simplicity, which is allowed because IND‑CPA only requires that ciphertexts hide the plaintext):

*Encryption* \(\text{Enc}(m)\):
1. Sample a random string \(r\) of the same length as \(m\).
2. Output the pair \((r,\, r \oplus m)\).

*Decryption* \(\text{Dec}((r, x))\): return \(r \oplus x\).

This construction is a textbook one‑time‑pad with the random pad transmitted in the clear.  It is **IND‑CPA**: the random pad masks the plaintext perfectly, so any two messages are indistinguishable to a PPT adversary.

However the scheme is *highly malleable*: for any \(\Delta\) the adversary can transform a ciphertext \((r, x)\) into \((r\oplus\Delta, x\oplus\Delta)\).  Decryption of the modified ciphertext yields the **same** plaintext \(m\), because
\[(r\oplus\Delta) \oplus (x\oplus\Delta) = r \oplus x = m.\]
Thus the adversary can produce a fresh ciphertext that decrypts to a previously encrypted message.

### 3.2 A UF‑CMA MAC
Take any standard strongly unforgeable MAC, e.g. HMAC‑SHA256 with a secret key.  By definition no PPT adversary can output a new valid tag for a message it has not seen before.

### 3.3 Attack on the E&M composition
The adversary interacts with the E&M construction as follows:
1. **Query** the encryption oracle on a chosen plaintext \(m\).  It receives \((c, t)\) where \(c = (r, r\oplus m)\) and \(t = \text{Tag}_{k_M}(m)\).
2. **Malleate** the ciphertext: pick any non‑zero \(\Delta\) and compute
   \[c' = (r\oplus\Delta, (r\oplus m)\oplus\Delta).\]
   By the property above, \(\text{Dec}_{k_E}(c') = m\).
3. Output the pair \((c', t)\) as a *forgery*.

The pair \((c', t)\) is **fresh** because \(c' \neq c\) (the attacker altered the ciphertext).  During verification the decryption step yields \(m\) and the MAC verification succeeds because the tag \(t\) is a valid tag for \(m\).  Consequently the attacker wins the INT‑CTXT game with non‑negligible probability (in fact, probability 1).

Since the underlying MAC is UF‑CMA, the attacker never forged a new MAC tag; the attack exploits only the malleability of the encryption scheme.  Therefore the E&M composition does **not** achieve generic AE security: the security proof that works for *any* IND‑CPA encryption cannot go through because there exist IND‑CPA schemes that break the INT‑CTXT property of the composed scheme.

## 4. Conclusion
*Generic security* means that the composition inherits AE security solely from IND‑CPA encryption and UF‑CMA MAC.  The Encrypt‑and‑MAC (E&M) construction fails this requirement: a simple IND‑CPA‑secure but malleable encryption scheme together with a strong MAC yields a scheme that can be forged, as demonstrated above.  Hence E&M is **not** generically secure, unlike the Encrypt‑then‑MAC (EtM) construction which does enjoy generic security.
