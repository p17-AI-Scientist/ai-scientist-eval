# Problem 2 – Authenticated Encryption  
**Answer file:** `/app/answers/A.md`

---  

## 1.  IND‑CPA security (Indistinguishability under Chosen‑Plaintext Attack)

### 1.1  Game description  

|   | Challenger | Adversary 𝔄 |
|---|------------|------------|
| **Setup** | 1. Run **KeyGen** to obtain a secret key *k*.  <br> 2. Give *k* to no one. | – |
| **Phase 1 (Encryption queries)** | On each query *m* ∈ 𝔐, return **Enc**ₖ(*m*). | May adaptively query any number of plaintexts. |
| **Challenge** | 1. 𝔄 outputs two equal‑length messages *(m₀,m₁)*.  <br>2. Challenger flips a uniform bit *b ← {0,1}* and returns *c* ← **Enc**ₖ(*m_b*). | Receives the challenge ciphertext *c*. |
| **Phase 2 (Encryption queries)** | Same as Phase 1 (queries may use *c*). | – |
| **Guess** | – | Outputs a bit *b'* as its guess for *b*. |

The adversary **wins** if *b' = b*.  

### 1.2  Advantage  

\[
\operatorname{Adv}^{\text{IND‑CPA}}_{\mathsf{E}}(\mathcal A)
:=\bigl|\Pr[b' = b] - \tfrac12\bigr|
\]

The probability is over the random key, the random bit *b*, and any internal randomness of the scheme and 𝔄.

### 1.3  Security requirement  

A symmetric encryption scheme 𝔈 is **IND‑CPA secure** if for every *probabilistic polynomial‑time* (PPT) adversary 𝔄 that runs in time *t* and makes at most *q* encryption queries,  

\[
\operatorname{Adv}^{\text{IND‑CPA}}_{\mathsf{E}}(\mathcal A) \le \operatorname{negl}(n),
\]

where *n* is the security parameter and *negl* is a negligible function (i.e. *o(1/p(n))* for any polynomial *p*). In words, no efficient adversary with feasible resources can distinguish which of the two chosen messages was encrypted with probability non‑negligibly better than random guessing.

---

## 2.  INT‑CTXT security (Integrity of Ciphertexts)

### 2.1  Game description  

|   | Challenger | Adversary 𝔄 |
|---|------------|------------|
| **Setup** | 1. Run **KeyGen** to obtain a secret key *k*. | – |
| **Encryption oracle** | On each query *m* ∈ 𝔐, return *c* ← **Enc**ₖ(*m*). | May issue any number *q* of adaptive queries. |
| **Forgery phase** | – | After the oracle phase, 𝔄 outputs a candidate ciphertext *c\* . |
| **Verification** | Run **Dec**ₖ(*c\*).  <br> If the output is a valid plaintext (i.e. the verification tag verifies) and *c\* was never returned by the encryption oracle, declare **win** for 𝔄; otherwise 𝔄 loses. | – |

### 2.2  Advantage  

\[
\operatorname{Adv}^{\text{INT‑CTXT}}_{\mathsf{E}}(\mathcal A)
:=\Pr[\text{𝔄 wins}]
\]

Again the probability is taken over the random key *k*, randomness of the scheme, and any randomness used by 𝔄.

### 2.3  Security requirement  

A scheme 𝔈 has **ciphertext integrity** (is INT‑CTXT secure) if for every PPT adversary 𝔄 making at most *q* encryption queries and running in time *t*,

\[
\operatorname{Adv}^{\text{INT‑CTXT}}_{\mathsf{E}}(\mathcal A) \le \operatorname{negl}(n).
\]

In other words, no feasible adversary can produce a *new* ciphertext that decrypts and verifies with non‑negligible probability.

---

## 3.  Authenticated Encryption (AE) security  

An **authenticated‑encryption** scheme 𝔈 = (KeyGen, Enc, Dec) is considered **secure** when it simultaneously satisfies both notions defined above:

* **IND‑CPA:** ciphertexts hide the underlying plaintexts, and  
* **INT‑CTXT:** any ciphertext that passes verification must have originated from the encryption oracle (or be the result of a legitimate decryption of a previously produced ciphertext).

Formally, for every PPT adversary 𝔄 that participates in either the IND‑CPA game *or* the INT‑CTXT game, using at most polynomial time *t(n)* and a polynomial number of oracle queries, we have  

\[
\operatorname{Adv}^{\text{IND‑CPA}}_{\mathsf{E}}(\mathcal A) \;+\;
\operatorname{Adv}^{\text{INT‑CTXT}}_{\mathsf{E}}(\mathcal A) \; \le\; \operatorname{negl}(n).
\]

Thus, the total “break‑advantage’’ of any realistic adversary is negligible in the security parameter.  

---  

### Remarks (exam‑style rigor)

* Both games are **adaptive**: the adversary may decide its queries based on all information gathered so far.  
* The definition of “new ciphertext’’ in INT‑CTXT is crucial; it excludes trivial wins where the adversary simply re‑plays a ciphertext obtained from the encryption oracle.  
* The **negligibility** condition captures the idea that the adversary’s advantage shrinks faster than the inverse of any polynomial as the security parameter grows. Consequently, any polynomial‑time attacker with feasible resources (time, memory, number of queries) has only an astronomically small chance of breaking the scheme.  

These two properties together guarantee that an AE scheme provides **confidentiality** (no information about the plaintext leaks) and **integrity/authenticity** (any accepted ciphertext is authentic). ∎
