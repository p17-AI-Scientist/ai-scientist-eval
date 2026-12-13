# Problem 2, Question A — IND-CPA and INT-CTXT Security for Authenticated Encryption

## 1. Authenticated Encryption (AE) Schemes — Syntax

An **authenticated encryption scheme** (or AE scheme) is a tuple of algorithms

\[
\Sigma = (\text{Gen}, \text{Enc}, \text{Dec}),
\]

where:

- $\text{Gen}(1^\lambda) \to k$: a key-generation algorithm that outputs a symmetric key $k$.
- $\text{Enc}_k(m; r) \to c$: the encryption algorithm that takes a key $k$, a plaintext message $m \in \{0,1\}^*$, and possibly randomness $r$, and outputs a ciphertext $c$.
- $\text{Dec}_k(c) \to m$ or $\bot$: the deterministic decryption algorithm that takes $k$ and a ciphertext $c$, and either returns the plaintext $m$ or the special symbol $\bot$ indicating invalidity.

In the **generic composition** setting, an AE scheme is built by composing an IND-CPA secure symmetric encryption scheme with an INT-CTXT secure integrity (often called a MAC) scheme. The two notions are defined separately below.

---

## 2. IND-CPA Security (Indistinguishability under Chosen-Plaintext Attacks)

### 2.1 Informal intuition

IND-CPA captures the guarantee that an eavesdropper who observes (arbitrarily many) ciphertexts **cannot distinguish** which of two chosen plaintexts was encrypted. In other words, the ciphertext reveals *no partial information* about the underlying plaintext.

### 2.2 The IND-CPA experiment

Let $\Sigma = (\text{Gen}, \text{Enc}, \text{Dec})$ be an AE scheme (more precisely, its encryption component). For a (probabilistic) adversary $\mathcal{A}$, the **IND-CPA experiment** $\text{Priv}_{\mathcal{A},\Sigma}^{\text{cpa}}(b)$ for a bit $b \in \{0,1\}$ proceeds as follows:

1. **Setup:** The challenger runs $k \xleftarrow{\$} \text{Gen}(1^\lambda)$.
2. **Challenge phase:** The adversary $\mathcal{A}$ is given oracle access to $\text{Enc}_k(\cdot)$. $\mathcal{A}$ may issue any number of encryption queries $m_1, m_2, \dots, m_q$, receiving $c_i = \text{Enc}_k(m_i)$ in return. After $\mathcal{A}$ outputs two equal-length messages $m_0, m_1$, the challenger picks a bit $b \xleftarrow{\$} \{0,1\}$ and returns the challenge ciphertext $c^* = \text{Enc}_k(m_b)$ to $\mathcal{A}$.
3. **Guess:** $\mathcal{A}$ may continue issuing encryption queries (but does **not** receive the challenge ciphertext as an answer to any query). Eventually $\mathcal{A}$ outputs a bit $b'$.

The experiment outputs $b'$ (the adversary's guess).

```
Experiment Priv^{cpa}_{A,Σ}(b):
    k ← Gen(1^λ)
    (m₀, m₁) ← A.EncOracle(k, ·)
    c* ← Enc_k(m_b)
    b' ← A.EncOracle(k, ·, c*)
    return b'
```

### 2.3 Advantage

The **advantage** of adversary $\mathcal{A}$ in breaking IND-CPA is defined as:

\[
\text{Adv}_{\Sigma}^{\text{ind-cpa}}(\mathcal{A}) = \Big| \Pr\big[\text{Priv}_{\mathcal{A},\Sigma}^{\text{cpa}}(0) = 1\big] - \Pr\big[\text{Priv}_{\mathcal{A},\Sigma}^{\text{cpa}}(1) = 1\big] \Big|.
\]

Equivalently, letting $\Pr[b'=b]$ denote the probability that $\mathcal{A}$ guesses correctly:

\[
\text{Adv}_{\Sigma}^{\text{ind-cpa}}(\mathcal{A}) = \big| 2 \cdot \Pr[b'=b] - 1 \big|.
\]

Intuitively, a random-guessing adversary has advantage $0$ (i.e., $\Pr[b'=b] = 1/2$), while an adversary with advantage close to $1$ can perfectly distinguish.

### 2.4 Security definition

The scheme $\Sigma$ is **IND-CPA secure** if for every probabilistic polynomial-time (PPT) adversary $\mathcal{A}$:

\[
\text{Adv}_{\Sigma}^{\text{ind-cpa}}(\mathcal{A}) \leq \text{negl}(\lambda),
\]

i.e., the advantage is a **negligible** function in the security parameter $\lambda$.

### 2.5 Resources consumed by the adversary

An adversary $\mathcal{A}$ is said to be $(q_e, t, \sigma)$-successful against IND-CPA if:

- $\mathcal{A}$ runs in time at most $t$;
- $\mathcal{A}$ makes at most $q_e$ encryption (query) queries;
- $\mathcal{A}$ observes a total of at most $\sigma$ ciphertext bits in total.

The scheme is IND-CPA secure if for every $(q_e, t, \sigma)$-adversary, the advantage is negligible:

\[
\text{Adv}_{\Sigma}^{\text{ind-cpa}}(q_e, t, \sigma) = \max_{\mathcal{A} \text{ uses these resources}} \text{Adv}_{\Sigma}^{\text{ind-cpa}}(\mathcal{A}) \leq \text{negl}(\lambda).
\]

---

## 3. INT-CTXT Security (Integrity of Ciphertexts)

### 3.1 Informal intuition

INT-CTXT captures **ciphertext integrity** (often also called "authenticity" or "unforgeability"). It guarantees that an adversary who observes one or more valid ciphertexts **cannot produce a new valid ciphertext** — that is, one that decrypts to something other than $\bot$. A valid forgery means a ciphertext $c^*$ such that $\text{Dec}_k(c^*) \neq \bot$ and $c^*$ was *not* output by the challenger's encryption oracle.

### 3.2 The INT-CTXT experiment

Let $\Sigma = (\text{Gen}, \text{Enc}, \text{Dec})$ be an AE scheme. The **INT-CTXT experiment** $\text{Forge}_{\mathcal{A},\Sigma}$ proceeds as follows:

1. **Setup:** The challenger runs $k \xleftarrow{\$} \text{Gen}(1^\lambda)$.
2. **Query phase:** The adversary $\mathcal{A}$ has access to the encryption oracle $\text{Enc}_k(\cdot)$. $\mathcal{A}$ may issue encryption queries $m_1, m_2, \dots, m_q$, receiving $c_i = \text{Enc}_k(m_i)$ in return. Let $\mathcal{C}$ denote the set of all ciphertexts returned by the oracle so far.
3. **Forge:** $\mathcal{A}$ outputs a **forgery** ciphertext $c^*$.
4. **Check:** The challenger computes $m^* = \text{Dec}_k(c^*)$. If $m^* \neq \bot$ and $c^* \notin \mathcal{C}$, then $\mathcal{A}$ **wins** (i.e., the experiment outputs $1$). Otherwise (if $m^* = \bot$ or $c^*$ was already seen), $\mathcal{A}$ **loses** (the experiment outputs $0$).

```
Experiment Forge_{A,Σ}:
    k ← Gen(1^λ)
    C ← ∅
    for i = 1, …, q_e:
        c_i ← Enc_k(m_i)   [queries chosen by A]
        C ← C ∪ {c_i}
    c* ← A.EncOracle(k, C)
    m* ← Dec_k(c*)
    return (m* ≠ ⊥) ∧ (c* ∉ C)
```

### 3.3 Advantage

The **advantage** of adversary $\mathcal{A}$ in breaking INT-CTXT is defined as:

\[
\text{Adv}_{\Sigma}^{\text{int-ctxt}}(\mathcal{A}) = \Pr\big[\text{Forge}_{\mathcal{A},\Sigma} = 1\big].
\]

This is simply the probability that $\mathcal{A}$ succeeds in producing a valid, fresh ciphertext.

### 3.4 Security definition

The scheme $\Sigma$ is **INT-CTXT secure** if for every PPT adversary $\mathcal{A}$:

\[
\text{Adv}_{\Sigma}^{\text{int-ctxt}}(\mathcal{A}) \leq \text{negl}(\lambda),
\]

i.e., the probability of a successful forgery is negligible.

### 3.5 Resources consumed by the adversary

An adversary $\mathcal{A}$ is said to be $(q_e, t, \sigma)$-successful against INT-CTXT if:

- $\mathcal{A}$ runs in time at most $t$;
- $\mathcal{A}$ makes at most $q_e$ encryption queries (chosen-plaintext, since the encryption oracle is public);
- $\mathcal{A}$ observes a total of at most $\sigma$ ciphertext bits.

The scheme is INT-CTXT secure if for every $(q_e, t, \sigma)$-adversary, the forgery probability is negligible:

\[
\text{Adv}_{\Sigma}^{\text{int-ctxt}}(q_e, t, \sigma) = \max_{\mathcal{A} \text{ uses these resources}} \text{Adv}_{\Sigma}^{\text{int-ctxt}}(\mathcal{A}) \leq \text{negl}(\lambda).
\]

---

## 4. AE Security as the Combination of IND-CPA and INT-CTXT

### 4.1 Definition

An AE scheme $\Sigma = (\text{Gen}, \text{Enc}, \text{Dec})$ is **secure** (sometimes called CCA-secure or AE-secure) if it is both IND-CPA secure and INT-CTXT secure.

More formally, for every PPT adversary $\mathcal{A}$, and for every choice of resource bounds $(q_e, t, \sigma)$:

\[
\text{Adv}_{\Sigma}^{\text{ae}}(q_e, t, \sigma) \leq \text{Adv}_{\Sigma}^{\text{ind-cpa}}(q_e, t, \sigma) + \text{Adv}_{\Sigma}^{\text{int-ctxt}}(q_e, t, \sigma) \leq \text{negl}(\lambda).
\]

The sum-of-advantages bound follows from a standard hybrid argument / union bound: an adversary that breaks the combined AE security notion must either break IND-CPA **or** break INT-CTXT (or both). Since both individual advantages are negligible, their sum is negligible.

### 4.2 Generic composition theorem

A fundamental result (Bellare–Namprempre, "Authenticated Encryption: Relations among notions and analysis of the generic composition paradigm") states:

> **Theorem (Generic Composition).** If $(E, D)$ is an IND-CPA secure encryption scheme and $M$ is an INT-CTXT secure MAC (unforgeable under chosen-message attacks), then the generic composition scheme $\Sigma = (\text{Gen}, \text{Enc}, \text{Dec})$ defined by
>
> \[
> \text{Enc}_k(m) = (c, \tau) \text{ where } c \leftarrow E_{k_1}(m),\;\; \tau \leftarrow M_{k_2}(c)
> \]
>
> (encryption-then-MAC) is an AE-secure scheme.

The standard composition modes are:

| Mode | Construction | Security |
|------|-------------|----------|
| Encrypt-then-MAC | $c \gets E_k(m)$, $\tau \gets M_k(c)$, output $(c, \tau)$ | IND-CPA + INT-CTXT |
| MAC-then-Encrypt | $\tau \gets M_k(m)$, $c \gets E_k(m \parallel \tau)$ | Only IND-CPA (not always INT-CTXT) |
| Encrypt-and-MAC | $c \gets E_k(m)$, $\tau \gets M_k(m)$, output $(c, \tau)$ | IND-CPA + INT-CTXT (under stronger conditions) |

Encrypt-then-MAC is the only mode provably achieving both IND-CPA and INT-CTXT simultaneously in the generic composition paradigm (Bellare–Namprempre 2000).

### 4.3 Summary of resource bounds

| Notion | Resources parameterized by | Meaning |
|--------|---------------------------|---------|
| IND-CPA | $(q_e, t, \sigma)$ | $q_e$ encryption queries; $t$ time; $\sigma$ total ciphertext bits observed |
| INT-CTXT | $(q_e, t, \sigma)$ | $q_e$ encryption queries; $t$ time; $\sigma$ total ciphertext bits observed |
| AE (combined) | $(q_e, t, \sigma)$ | Same parameters; advantage bounded by sum of both individual advantages |

An AE scheme is secure precisely when **no** efficient adversary — limited in encryption queries, running time, and data observed — can either distinguish encryptions (break IND-CPA) or forge a new valid ciphertext (break INT-CTXT), each with non-negligible probability.

---

## 5. References

1. M. Bellare and C. Namprempre, "Authenticated Encryption: Relations among notions and analysis of the generic composition paradigm," *Lecture Notes in Computer Science*, vol. 1833, pp. 531–545, 2000.
2. M. Bellare and P. Rogaway, "The security of triple encryption and a framework for code-based protocol analysis," *Crypto 2004*.
3. P. Rogaway and T. Shrimpton, "A provable-security-bundle cryptographic construction," *Journal of Cryptology*, 2006.
4. D. Boneh and V. Shoup, *A Graduate Course in Applied Cryptography*, 2024.
