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

# Problem 2, Question A — Security Definitions for Authenticated Encryption

## The Authenticated Encryption (AE) Scheme

An AE scheme is a triplet of probabilistic algorithms $\mathcal{AE} = (\mathsf{Gen}, \mathsf{Enc}, \mathsf{Dec})$:

- $\mathsf{Gen}(1^\lambda) \to k$: On input a security parameter $1^\lambda$, outputs a symmetric key $k$.
- $\mathsf{Enc}_k(m) \to c$: On input a key $k$ and a plaintext message $m$, outputs a ciphertext $c$.
- $\mathsf{Dec}_k(c) \to m$ or $\perp$: On input a key $k$ and a ciphertext $c$, outputs either a plaintext $m$ or a special symbol $\perp$ denoting rejection.

---

## 1. IND-CPA Security (Indistinguishability under Chosen Plaintext Attacks)

### Security Game

The IND-CPA security game is played between a challenger $\mathcal{C}$ and an adversary $\mathcal{A}$. The game proceeds as follows:

```
IND-CPA Game for an AE Scheme AE = (Gen, Enc, Dec):

1.  $k \xleftarrow{\$} \mathsf{Gen}(1^\lambda)$
2.  $b \xleftarrow{\$} \{0, 1\}$
3.  $\mathcal{A}$ is given oracle access to $\mathsf{Enc}_k(\cdot)$ (the real encryption oracle).
4.  $\mathcal{A}$ may issue an arbitrary polynomial number of encryption queries $m^{(i)}$, receiving $c^{(i)} = \mathsf{Enc}_k(m^{(i)})$ in return.
5.  $\mathcal{A}$ outputs a pair of equal-length messages $(m_0, m_1)$ with $|m_0| = |m_1|$.
6.  $\mathcal{C}$ computes the challenge ciphertext $c^* \leftarrow \mathsf{Enc}_k(m_b)$ and sends $c^*$ to $\mathcal{A}$.
7.  $\mathcal{A}$ continues to have oracle access to $\mathsf{Enc}_k(\cdot)$ (it may query $m_0$ or $m_1$ after the challenge; this would yield $c^*$ again, which does not help the adversary distinguish $b$).
8.  $\mathcal{A}$ outputs a bit $b'$.
9.  $\mathcal{A}$ wins if $b' = b$.
```

### Advantage

The advantage of adversary $\mathcal{A}$ in the IND-CPA game is defined as:

$$\displaystyle \mathbf{Adv}^{\text{IND-CPA}}_{\mathcal{AE}}(\mathcal{A}) \;=\; \bigl| \Pr[b' = b] - \tfrac{1}{2} \bigr| \;=\; \frac{1}{2} \, \bigl| \Pr[b' = 1 \mid b = 1] - \Pr[b' = 1 \mid b = 0] \bigr|.$$

Equivalently, letting $\Pr[b' = b]$ denote the probability over the random choices of $k$, $b$, and the internal coins of $\mathcal{A}$:

$$\mathbf{Adv}^{\text{IND-CPA}}_{\mathcal{AE}}(\mathcal{A}) \;=\; \left| \Pr\!\Bigl[\,\bigl(k \xleftarrow{\$} \mathsf{Gen};\; b \xleftarrow{\$} \{0,1\};\; c \leftarrow \mathsf{Enc}_k(m_b);\; b' \leftarrow \mathcal{A}^{\mathsf{Enc}_k(\cdot)}(m_0, m_1, c) = b\Bigr)\right] - \frac{1}{2} \right|.$$

### Meaning

An AE scheme is **IND-CPA secure** if for every probabilistic polynomial-time (PPT) adversary $\mathcal{A}$, the advantage $\mathbf{Adv}^{\text{IND-CPA}}_{\mathcal{AE}}(\mathcal{A})$ is a **negligible function** of the security parameter $\lambda$. That is, no efficient adversary can distinguish encryptions of two chosen equal-length messages from a random guess with non-negligible advantage.

---

## 2. INT-CTXT Security (Integrity of Ciphertexts)

### Security Game

The INT-CTXT security game is played between a challenger $\mathcal{C}$ and an adversary $\mathcal{A}$:

```
INT-CTXT Game for an AE Scheme AE = (Gen, Enc, Dec):

1.  $k \xleftarrow{\$} \mathsf{Gen}(1^\lambda)$
2.  $\mathcal{A}$ is given oracle access to $\mathsf{Enc}_k(\cdot)$.
3.  $\mathcal{A}$ may issue an arbitrary polynomial number of encryption queries $m^{(i)}$, receiving $c^{(i)} = \mathsf{Enc}_k(m^{(i)})$ in return.
    Let $\mathcal{S} = \{c^{(1)}, c^{(2)}, \ldots\}$ be the set of all ciphertexts returned by the oracle.
4.  $\mathcal{A}$ outputs a single ciphertext $c^*$.
5.  $\mathcal{A}$ wins if:
    - $\mathsf{Dec}_k(c^*) \neq \perp$  (the ciphertext is valid/not rejected), and
    - $c^* \notin \mathcal{S}$           (the ciphertext is "fresh", i.e., not previously returned by the encryption oracle).
```

A diagram illustrating the game flow:

```
                ┌─────────────────────────────────────────────┐
                │             Challenger                       │
                │                                              │
   ┌───────┐    │     k ← Gen(1^λ)                            │
   │       │    │                                              │
   │  A    │◄──►│     Enc_k(·) oracle                          │
   │       │    │                                              │
   └───┬───┘    │     ┌──────────────────┐                     │
       │        │     │  Output c*       │                     │
       │ c^(i)  │     └───────┬──────────┘                     │
       │◄───────┘             │                                │
       │                      ▼                                │
       │              ┌───────────────────┐                    │
       │              │ Check:            │                    │
       │              │ Dec_k(c*) ≠ ⊥  AND│                    │
       │              │ c* ∉ S            │                    │
       │              └───────────────────┘                    │
       │                      │                                │
       │                  ┌───┴───┐                            │
       │                  │ Wins  │ (A succeeds)               │
       └──────────────────┘       └────────────────────────────
```

### Advantage

The advantage of adversary $\mathcal{A}$ in the INT-CTXT game is:

$$\displaystyle \mathbf{Adv}^{\text{INT-CTXT}}_{\mathcal{AE}}(\mathcal{A}) \;=\; \Pr\bigl[\,\mathcal{A}\ \text{wins the INT-CTXT game}\,\].$$

Explicitly:

$$\mathbf{Adv}^{\text{INT-CTXT}}_{\mathcal{AE}}(\mathcal{A}) \;=\; \Pr\!\Bigl[\,\bigl(k \xleftarrow{\$} \mathsf{Gen};\; c^* \leftarrow \mathcal{A}^{\mathsf{Enc}_k(\cdot)};\; \mathsf{Dec}_k(c^*) \neq \perp \ \wedge\ c^* \notin \mathcal{S}\,\bigr)\Bigr].$$

### Meaning

An AE scheme is **INT-CTXT secure** if for every PPT adversary $\mathcal{A}$, the advantage $\mathbf{Adv}^{\text{INT-CTXT}}_{\mathcal{AE}}(\mathcal{A})$ is a negligible function of $\lambda$. That is, no efficient adversary can forge a valid ciphertext that was not produced by the encryption oracle.

---

## 3. Combined AE Security

An AE scheme $\mathcal{AE} = (\mathsf{Gen}, \mathsf{Enc}, \mathsf{Dec})$ is considered **secure** (or simply **AE-secure**) if it is both IND-CPA secure and INT-CTXT secure. In formal terms:

> For every PPT adversary $\mathcal{A}$ making at most $q$ encryption queries and running in time at most $T$, both
>
> $$\mathbf{Adv}^{\text{IND-CPA}}_{\mathcal{AE}}(\mathcal{A}) \leq \mathsf{negl}(\lambda) \quad\text{and}\quad \mathbf{Adv}^{\text{INT-CTXT}}_{\mathcal{AE}}(\mathcal{A}) \leq \mathsf{negl}(\lambda),$$
>
> where $\mathsf{negl}(\cdot)$ denotes a negligible function in the security parameter $\lambda$.

### Resources Consumed by the Adversary

The security definition constrains the adversary in the following resources:

1. **Computational power (time):** The adversary must be a PPT algorithm. Its total running time — including all oracle queries and the final output phase — must be bounded by a polynomial in $\lambda$.

2. **Number of queries:** The adversary may issue at most a polynomial (in $\lambda$) number of queries to the encryption oracle. In the IND-CPA game, this includes the query to obtain the challenge ciphertext (which is one additional "query" in practice). In the INT-CTXT game, this is simply the number of plaintexts the adversary submits to the encryption oracle before producing its forgery.

3. **Key space:** The key $k$ is chosen uniformly at random from the key space generated by $\mathsf{Gen}(1^\lambda)$, and the adversary has no prior information about $k$.

### Relationship Between IND-CPA + INT-CTXT and CCA2 Security

A foundational result in authenticated encryption (Bellare and Rogaway, 1995; Bellare and Namprempre, 2000) establishes that an AE scheme that is both IND-CPA and INT-CTXT secure achieves **indistinguishability under adaptive chosen-ciphertext attacks (IND-CCA2)**, which is the standard notion of confidentiality in the presence of an adversary that can obtain decryptions of any ciphertexts of its choice (except the challenge itself). This result justifies why the combination of IND-CPA and INT-CTXT is regarded as the gold-standard security notion for authenticated encryption schemes.

The key insight is that **INT-CTXT prevents forgery** (so any ciphertext the adversary submits to a decryption oracle must have been seen before), while **IND-CPA provides confidentiality** for the encryption of chosen plaintexts. Together, they ensure that the AE scheme resists both eavesdropping and active tampering.

## Earlier part 2

## Question B (6 points)

One way to build an AE scheme is to compose a symmetric encryption scheme and a MAC scheme. There are three options for doing so: EtM, MtE and E&M. Given a symmetric encryption scheme with algorithms (KGen$_E$, Enc, Dec) and a MAC scheme with algorithms (KGen$_M$, Tag, Vfy), describe each of these options.

## How to submit

Write your complete answer to `/app/answers/B.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 2

# Problem 2, Question B — Composing Encryption and MAC for Authenticated Encryption

## Problem Setup

We are given:

- A symmetric encryption scheme $\Sigma_E = (\mathsf{KGen}_E, \mathsf{Enc}, \mathsf{Dec})$, where
  - $\mathsf{KGen}_E(1^\lambda) \to k_E$,
  - $\mathsf{Enc}_{k_E}(m) \to c$,
  - $\mathsf{Dec}_{k_E}(c) \to m \text{ or } \perp$.

- A message authentication code scheme $\Sigma_M = (\mathsf{KGen}_M, \mathsf{Tag}, \mathsf{Vfy})$, where
  - $\mathsf{KGen}_M(1^\lambda) \to k_M$,
  - $\mathsf{Tag}_{k_M}(m) \to t$,
  - $\mathsf{Vfy}_{k_M}(m, t) \to \{0, 1\}$ (accept or reject).

We wish to construct an authenticated encryption (AE) scheme $\mathcal{AE} = (\mathsf{KGen}, \mathsf{Enc}, \mathsf{Dec})$ by composing these two primitives. Three standard composition strategies exist: **Encrypt-then-MAC (EtM)**, **MAC-then-Encrypt (MtE)**, and **Encrypt-and-MAC (E&M)**. Each uses two independent keys $(k_E, k_M)$ generated independently.

---

## 1. Encrypt-then-MAC (EtM)

### Encryption

On input message $m$:

1. Compute the ciphertext $c \leftarrow \mathsf{Enc}_{k_E}(m)$.
2. Compute the MAC tag $t \leftarrow \mathsf{Tag}_{k_M}(c)$ on the ciphertext $c$.
3. Output the authenticated ciphertext $\tau = (c, t)$.

Formally:
$$\mathsf{Enc}_{(k_E, k_M)}(m) \;=\; \bigl(\,\mathsf{Enc}_{k_E}(m),\; \mathsf{Tag}_{k_M}\bigl(\mathsf{Enc}_{k_E}(m)\bigr)\,\bigr).$$

### Decryption

On input authenticated ciphertext $\tau = (c, t)$:

1. First verify the tag: check whether $\mathsf{Vfy}_{k_M}(c, t) = 1$.
2. If verification **fails** ($\mathsf{Vfy}_{k_M}(c, t) = 0$), output $\perp$ and **do not** attempt decryption.
3. If verification **succeeds**, compute $m \leftarrow \mathsf{Dec}_{k_E}(c)$ and output $m$.

Formally:
$$\mathsf{Dec}_{(k_E, k_M)}(c, t) \;=\; \begin{cases}
\mathsf{Dec}_{k_E}(c) & \text{if } \mathsf{Vfy}_{k_M}(c, t) = 1, \\
\perp & \text{otherwise.}
\end{cases}$$

### Security Properties

EtM is the **recommended and provably secure** composition strategy. A foundational result by Bellare and Namprempre (2000) proves that if the underlying encryption scheme is IND-CPA secure and the MAC scheme is EUF-CMA (existentially unforgeable under chosen-message attacks) secure, then the resulting EtM scheme is AE-secure (i.e., IND-CPA + INT-CTXT secure).

The key insight is that the MAC authenticates the ciphertext **before** decryption takes place. Any tampering with the ciphertext is detected by MAC verification, which happens first. This means the decryption oracle never sees malformed ciphertexts, preventing decryption-oracle-based attacks. EtM also naturally yields INT-CTXT security because a valid tag proves that the ciphertext has not been altered.

---

## 2. MAC-then-Encrypt (MtE)

### Encryption

On input message $m$:

1. Compute the MAC tag $t \leftarrow \mathsf{Tag}_{k_M}(m)$ on the plaintext $m$.
2. Concatenate the message with the tag: $m' = m \mathbin\| t$.
3. Compute the ciphertext $c \leftarrow \mathsf{Enc}_{k_E}(m \mathbin\| t)$.
4. Output the ciphertext $c$.

Formally:
$$\mathsf{Enc}_{(k_E, k_M)}(m) \;=\; \mathsf{Enc}_{k_E}\Bigl(m \mathbin\| \mathsf{Tag}_{k_M}(m)\Bigr).$$

### Decryption

On input ciphertext $c$:

1. First decrypt to obtain the candidate plaintext and tag: $(m', t') \leftarrow \mathsf{Dec}_{k_E}(c)$.
2. Then verify the tag: check whether $\mathsf{Vfy}_{k_M}(m', t') = 1$.
3. If verification **succeeds**, output $m'$.
4. If verification **fails**, output $\perp$.

Formally:
$$\mathsf{Dec}_{(k_E, k_M)}(c) \;=\; \begin{cases}
m' & \text{if } (m', t') = \mathsf{Dec}_{k_E}(c) \text{ and } \mathsf{Vfy}_{k_M}(m', t') = 1, \\
\perp & \text{otherwise.}
\end{cases}$$

### Security Properties

MtE is **problematic in general**. The main issue is that decryption is performed *before* MAC verification. An adversary can submit a malformed ciphertext $c$ to the decryption oracle, which will attempt to decrypt it before checking whether the (hidden) tag is valid. If the encryption scheme uses a padding-based cipher (e.g., AES in CBC mode with PKCS#7 padding), this can lead to **padding oracle attacks**: the decryption routine may produce distinguishable error messages (padding error vs. MAC error) depending on the structure of the decrypted plaintext, leaking information about the plaintext one bit at a time.

MtE is provably secure only under additional assumptions (e.g., if the encryption scheme is a secure authenticated channel or a randomized stream cipher with appropriate properties). In the general case, MtE does **not** guarantee IND-CPA + INT-CTXT security. Notably, MtE is not known to be secure under the standard IND-CPA + EUF-CMA assumptions alone.

> **Remark:** Despite this theoretical weakness, MtE was used in protocols such as IPsec ESP and TLS 1.0/1.1. In practice, these protocols mitigated the risk by always computing the MAC over the ciphertext *and* including a header (e.g., length), and by ensuring that decryption errors always produce the same error response regardless of the underlying cause.

---

## 3. Encrypt-and-MAC (E&M)

### Encryption

On input message $m$:

1. Independently compute the ciphertext $c \leftarrow \mathsf{Enc}_{k_E}(m)$.
2. Independently compute the MAC tag $t \leftarrow \mathsf{Tag}_{k_M}(m)$ on the plaintext $m$.
3. Output the pair $\tau = (c, t)$.

Formally:
$$\mathsf{Enc}_{(k_E, k_M)}(m) \;=\; \bigl(\,\mathsf{Enc}_{k_E}(m),\; \mathsf{Tag}_{k_M}(m)\,\bigr).$$

### Decryption

On input authenticated ciphertext $\tau = (c, t)$:

1. First decrypt to recover the candidate plaintext: $m' \leftarrow \mathsf{Dec}_{k_E}(c)$.
2. Then verify the tag: check whether $\mathsf{Vfy}_{k_M}(m', t) = 1$.
3. If verification **succeeds**, output $m'$.
4. If verification **fails**, output $\perp$.

Formally:
$$\mathsf{Dec}_{(k_E, k_M)}(c, t) \;=\; \begin{cases}
m' & \text{if } m' = \mathsf{Dec}_{k_E}(c) \text{ and } \mathsf{Vfy}_{k_M}(m', t) = 1, \\
\perp & \text{otherwise.}
\end{cases}$$

### Security Properties

E&M is also **problematic in general**. The primary issue is that both the encryption and the MAC operate on the *plaintext* independently. This creates several vulnerabilities:

- **Plaintext information leakage via the MAC tag:** Since the tag $t$ is computed on the plaintext $m$, and the tag itself is part of the transmitted ciphertext, an adversary may learn information about $m$ from observing $t$ — even without being able to decrypt $c$. If the MAC is not a pseudorandom function (PRF), the tag may leak bits of the plaintext. Even with a PRF-based MAC, the tag reveals that the ciphertext is authentic, which may not be desired.

- **No protection of the ciphertext by encryption:** The encryption does not "cover" the MAC, so an adversary can alter $c$ without affecting $t$. The decryption will attempt to decrypt the altered ciphertext and then check whether the (possibly unrelated) tag matches the decrypted plaintext — which will almost certainly fail. This makes E&M susceptible to message replacement attacks and does not provide strong integrity guarantees.

- **No IND-CPA security:** E&M fails to achieve IND-CPA security in general. The MAC tag $t = \mathsf{Tag}_{k_M}(m)$ may allow an adversary to distinguish encryptions of two chosen plaintexts, since the tag may correlate with the plaintext in a way that breaks indistinguishability.

E&M can be proven secure under stronger assumptions (e.g., if the MAC is a secure PRF and the encryption scheme is secure against known-plaintext attacks), but it is **not** AE-secure under the standard IND-CPA + EUF-CMA assumptions alone.

---

## Comparison Summary

| Aspect | EtM (Encrypt-then-MAC) | MtE (MAC-then-Encrypt) | E&M (Encrypt-and-MAC) |
|---|---|---|---|
| **What the MAC covers** | Ciphertext $c$ | Plaintext $m$ | Plaintext $m$ |
| **Order of operations** | Encrypt, then MAC the result | MAC the plaintext, then encrypt both | Encrypt and MAC plaintext independently |
| **Verification before decryption** | Yes (MAC verified on $c$ before $\mathsf{Dec}$) | No (decrypt first, then verify MAC) | No (decrypt first, then verify MAC) |
| **Proven AE-secure (IND-CPA + EUF-CMA)** | Yes | No (requires extra assumptions) | No (requires extra assumptions) |
| **Padding oracle risk** | None | Possible (decryption before verification) | Possible (decryption before verification) |
| **MAC tag leaks plaintext?** | No (tag is on ciphertext) | No (tag is encrypted) | Yes (tag is on plaintext, sent in clear) |
| **Protocol usage** | TLS 1.3, SSH (recommended) | IPsec ESP, TLS 1.0/1.1 | Rarely used in practice |

### Intuition

- **EtM** is the "right" way to compose encryption and MAC because the MAC authenticates what is actually being transmitted (the ciphertext), and verification occurs before decryption — so the decryption oracle is never exposed to malformed inputs.

- **MtE** is fragile because the decryption is performed before verification, potentially leaking information through decryption errors.

- **E&M** is insecure because the MAC tag itself is computed on the plaintext and transmitted in the clear, which can leak information about the message.
