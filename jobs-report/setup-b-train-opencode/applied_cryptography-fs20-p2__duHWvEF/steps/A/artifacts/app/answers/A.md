# Problem 2A: Security Definitions for Authenticated Encryption

## 1. Preliminaries

Let $\mathcal{E} = (\mathsf{Enc}, \mathsf{Dec})$ be an authenticated encryption (AE) scheme. We assume a key generation algorithm $\mathsf{KG}$ that outputs a key $k$ from a key space $\mathcal{K}$. For a key $k \in \mathcal{K}$, nonce $n$, and plaintext $m \in \mathcal{M}$, we write $c = \mathsf{Enc}_k(n, m)$ and $(m', \text{rej}) = \mathsf{Dec}_k(n, c)$, where $\text{rej} \in \{\top, \bot\}$ is a validity bit (or equivalently, $\mathsf{Dec}$ outputs $\perp$ on rejection).

The nonce $n$ is drawn from a nonce space $\mathcal{N}$. Throughout this answer we assume non-repeating nonces (i.e., the adversary never queries $\mathsf{Enc}$ with the same nonce twice). We also assume that $\mathsf{Enc}$ is a randomized algorithm (the randomness used internally is not exposed to the adversary).

---

## 2. IND-CPA Security (Indistinguishability under Chosen Plaintext Attacks)

### 2.1 Adversary

An adversary $\mathcal{A}$ for IND-CPA is a (probabilistic) algorithm that has access to an **encryption oracle** $\mathsf{Enc}_k(\cdot)$, where $k \leftarrow \mathsf{KG}$ is a uniformly random key unknown to $\mathcal{A}$. $\mathcal{A}$ may submit plaintext-nonce pairs $(n, m)$ to the oracle and receive the corresponding ciphertexts. $\mathcal{A}$ does **not** have access to any decryption oracle (the scheme is only required to be secure against chosen-plaintext attacks, not chosen-ciphertext attacks).

### 2.2 IND-CPA Game (Left-or-Right Encryption)

We define the game $\text{IndCpa}^{\mathcal{E}, \mathcal{A}}_{\mathsf{LR}}(b)$ for a bit $b \in \{0, 1\}$:

1. **Key generation.** The challenger picks $k \leftarrow \mathsf{KG}$.
2. **Phase 1 (Oracle access).** The adversary $\mathcal{A}$ may make arbitrary $\mathsf{LR}$-encryption queries of the form $(n_0, n_1, m_0, m_1)$, with the following constraint: the nonces must be distinct across all queries. (Typically one fixes $n_0 = n_1 = n$ for simplicity.) The oracle responds with $c = \mathsf{Enc}_k(n, m_b)$, i.e., it encrypts $m_b$ under nonce $n$. Here $m_0$ and $m_1$ are required to be of equal length.
3. **Guess.** The adversary outputs a bit $b' \in \{0, 1\}$.

The adversary wins if $b' = b$.

### 2.3 Advantage

The IND-CPA advantage of $\mathcal{A}$ against $\mathcal{E}$ is defined as:

$$
\mathsf{Adv}^{\text{ind-cpa}}_{\mathcal{E}}(\mathcal{A}) \;=\; \Bigl| \Pr\bigl[\text{IndCpa}^{\mathcal{E}, \mathcal{A}}_{\mathsf{LR}}(1) \Rightarrow b' = 1\bigr] \;-\; \Pr\bigl[\text{IndCpa}^{\mathcal{E}, \mathcal{A}}_{\mathsf{LR}}(0) \Rightarrow b' = 1\bigr] \Bigr|
$$

Equivalently, using the standard notation of two experiments $\text{Exp}^0$ and $\text{Exp}^1$:

$$
\mathsf{Adv}^{\text{ind-cpa}}_{\mathcal{E}}(\mathcal{A}) \;=\; \Bigl| \Pr\bigl[\text{Exp}^1: b' = 1\bigr] \;-\; \Pr\bigl[\text{Exp}^0: b' = 1\bigr] \Bigr|
$$

### 2.4 Security Definition

The scheme $\mathcal{E}$ is said to be **IND-CPA secure** if for every efficient adversary $\mathcal{A}$, the advantage $\mathsf{Adv}^{\text{ind-cpa}}_{\mathcal{E}}(\mathcal{A})$ is negligible.

### 2.5 Resources Consumed

The adversary's resources are measured by:

- **Number of encryption queries** (i.e., the number of $\mathsf{LR}$ oracle calls).
- **Total plaintext length** queried to the oracle.
- **Running time** of $\mathcal{A}$.

An AE scheme is IND-CPA secure if for every adversary $\mathcal{A}$ running in time $T$ and making at most $q_E$ encryption queries (with total query length at most $\sigma$ bits), the advantage is negligible in the security parameter:

$$
\mathsf{Adv}^{\text{ind-cpa}}_{\mathcal{E}}(\mathcal{A}) \;\le\; \varepsilon(\lambda),
$$

where $\varepsilon(\lambda)$ is a negligible function and $\lambda$ is the security parameter.

---

## 3. INT-CTXT Security (Integrity of Ciphertexts)

### 3.1 Adversary

An adversary $\mathcal{A}$ for INT-CTXT is a (probabilistic) algorithm that has access to both an **encryption oracle** $\mathsf{Enc}_k(\cdot)$ and a **decryption oracle** $\mathsf{Dec}_k(\cdot)$, where $k \leftarrow \mathsf{KG}$. However, there is a critical restriction: $\mathcal{A}$ is **not allowed** to submit a ciphertext to the decryption oracle that was previously output by the encryption oracle under the same nonce. This is the "no fresh ciphertext" constraint.

### 3.2 INT-CTXT Game

We define the game $\text{IntCtxt}^{\mathcal{E}, \mathcal{A}}$:

1. **Key generation.** The challenger picks $k \leftarrow \mathsf{KG}$.
2. **Oracle access.** The adversary $\mathcal{A}$ may adaptively query:
   - **Encryption oracle:** On input $(n, m)$, the oracle returns $c = \mathsf{Enc}_k(n, m)$, recording $(n, c)$ as a "known" ciphertext.
   - **Decryption oracle:** On input $(n, c)$, the oracle returns $m' = \mathsf{Dec}_k(n, c)$ (or rejects if invalid). The adversary is **forbidden** from querying a pair $(n, c)$ for which $c = \mathsf{Enc}_k(n, m)$ was previously returned for some $m$ (i.e., the adversary cannot submit a "fresh" ciphertext that was generated by the encryption oracle under the same nonce).
3. **Forge.** After the oracle phase, $\mathcal{A}$ outputs a pair $(n^*, c^*)$.

### 3.3 Winning Condition

The adversary $\mathcal{A}$ **wins** (or **succeeds**) if:

1. $\mathsf{Dec}_k(n^*, c^*) \neq \perp$ (the ciphertext is accepted), **and**
2. The pair $(n^*, c^*)$ is **fresh**, meaning $c^*$ was **not** returned by the encryption oracle on any query $(n, m)$ with $n = n^*$.

If $\mathcal{A}$ wins, it has produced a **forgery** — a valid ciphertext that it did not obtain directly from the encryption oracle.

### 3.4 Advantage

The INT-CTXT advantage of $\mathcal{A}$ against $\mathcal{E}$ is:

$$
\mathsf{Adv}^{\text{int-ctxt}}_{\mathcal{E}}(\mathcal{A}) \;=\; \Pr\bigl[\text{IntCtxt}^{\mathcal{E}, \mathcal{A}} : \mathcal{A} \text{ wins}\bigr]
$$

### 3.5 Security Definition

The scheme $\mathcal{E}$ is said to be **INT-CTXT secure** if for every efficient adversary $\mathcal{A}$, the advantage $\mathsf{Adv}^{\text{int-ctxt}}_{\mathcal{E}}(\mathcal{A})$ is negligible.

### 3.6 Resources Consumed

The adversary's resources are measured by:

- **Number of encryption queries.**
- **Number of decryption queries.**
- **Total length of plaintexts** sent to the encryption oracle.
- **Total length of ciphertexts** sent to the decryption oracle.
- **Running time** of $\mathcal{A}$.

An AE scheme is INT-CTXT secure if for every adversary $\mathcal{A}$ running in time $T$, making at most $q_E$ encryption queries, $q_D$ decryption queries, with total query length bounded by $\sigma$ bits, the advantage is negligible:

$$
\mathsf{Adv}^{\text{int-ctxt}}_{\mathcal{E}}(\mathcal{A}) \;\le\; \varepsilon(\lambda),
$$

where $\varepsilon(\lambda)$ is negligible in the security parameter $\lambda$.

---

## 4. Security of an AE Scheme

### 4.1 Combined Definition

An authenticated encryption scheme $\mathcal{E}$ is **secure** if it is both IND-CPA secure and INT-CTXT secure. That is, for every efficient adversary $\mathcal{A}_1$ (targeting confidentiality) and every efficient adversary $\mathcal{A}_2$ (targeting integrity), both advantages are negligible:

$$
\mathsf{Adv}^{\text{ind-cpa}}_{\mathcal{E}}(\mathcal{A}_1) \;\le\; \varepsilon_1(\lambda) \quad \text{and} \quad \mathsf{Adv}^{\text{int-ctxt}}_{\mathcal{E}}(\mathcal{A}_2) \;\le\; \varepsilon_2(\lambda)
$$

where $\varepsilon_1(\lambda)$ and $\varepsilon_2(\lambda)$ are negligible functions.

### 4.2 Formal Theorem (Generic Composition)

A fundamental result in AE security (Bellare and Namprempre, 2000) states that if one uses the **ENCRYPT-THEN-MAC** generic composition — i.e., computing $c = \mathsf{Enc}_k(n, m)$ and then $\tau = \mathsf{MAC}_k(c)$, and outputting $c \| \tau$ — then:

1. If the underlying symmetric encryption scheme is IND-CPA secure and the MAC is strongly unforgeable under chosen-message attacks (SUF-CMA), then the composed AE scheme is secure (IND-CPA + INT-CTXT).
2. More generally, an AE scheme is secure if and only if both IND-CPA and INT-CTXT hold.

### 4.3 Resources for Combined Security

For the combined notion, the adversary may interact with both the encryption and (in the INT-CTXT game) decryption oracles. The total resources are bounded by:

- **Running time** $T$.
- **Total encryption queries** $q_E$.
- **Total decryption queries** $q_D$.
- **Total query length** $\sigma$ (sum of all plaintext and ciphertext lengths).
- **Number of distinct nonces** used.

The scheme is secure if there exists a negligible function $\varepsilon(\lambda)$ such that for **all** adversaries $\mathcal{A}$ with these resource bounds:

$$
\mathsf{Adv}^{\text{ind-cpa}}_{\mathcal{E}}(\mathcal{A}) \;+\; \mathsf{Adv}^{\text{int-ctxt}}_{\mathcal{E}}(\mathcal{A}) \;\le\; \varepsilon(\lambda).
$$

This additive bound reflects that breaking *either* confidentiality *or* integrity constitutes a break of the authenticated encryption scheme as a whole.

---

## 5. Summary Table

| Notion | Adversary Has | Goal | Advantage | What It Ensures |
|--------|--------------|------|-----------|-----------------|
| **IND-CPA** | Encryption oracle $\mathsf{Enc}_k$ | Distinguish encryption of $m_0$ vs $m_1$ | $\left| \Pr[b'=1 \mid b=1] - \Pr[b'=1 \mid b=0] \right|$ | Confidentiality: ciphertexts reveal nothing about plaintexts |
| **INT-CTXT** | $\mathsf{Enc}_k$ and $\mathsf{Dec}_k$ (no fresh ciphertext queries) | Forge a valid $(n^*, c^*)$ | $\Pr[\mathcal{A} \text{ forges}]$ | Integrity: adversary cannot produce a new valid ciphertext |
| **AE Secure** | Either (or combined) | Break either notion | $\mathsf{Adv}^{\text{ind-cpa}} + \mathsf{Adv}^{\text{int-ctxt}}$ | Both confidentiality and integrity simultaneously |

---

*End of Answer.*
