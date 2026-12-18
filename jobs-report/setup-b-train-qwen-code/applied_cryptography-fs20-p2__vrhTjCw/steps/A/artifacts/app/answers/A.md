# Problem 2, Question A — Authenticated Encryption Security Notions

## 1. IND-CPA Security (Indistinguishability under Chosen Plaintext Attacks)

### Intuition

IND-CPA captures the guarantee that an encryption scheme reveals **no information** about the plaintext to an adversary who can encrypt arbitrary plaintexts of her choice, except for the lengths of the ciphertexts. In other words, no efficient adversary can distinguish encryptions of two chosen plaintexts with probability significantly better than a random guess.

### Formal Game

Let $\Pi = (\mathsf{Gen}, \mathsf{Enc}, \mathsf{Dec})$ be an encryption scheme. The **IND-CPA indistinguishability game** between a challenger and an adversary $\mathcal{A}$ proceeds as follows:

1. **Setup:** The challenger runs $k \leftarrow \mathsf{Gen}(1^\lambda)$ and gives $k$ to $\mathcal{A}$.

2. **Challenge bit:** The challenger chooses a bit $b \xleftarrow{\$} \{0, 1\}$.

3. **First query:** $\mathcal{A}$ outputs two equal-length plaintexts $m_0, m_1 \in \{0, 1\}^n$ (where $n$ is the message length).

4. **Challenge ciphertext:** The challenger computes $c^* \leftarrow \mathsf{Enc}_k(m_b)$ and gives $c^*$ to $\mathcal{A}$.

5. **Additional queries (optional in the standard definition for symmetric-key AE):** $\mathcal{A}$ may continue to make encryption queries $\mathsf{Enc}_k(\cdot)$ (in the public-key setting, $\mathcal{A}$ has the public key and only receives the challenge ciphertext with no oracle access; for symmetric-key AE the definition above is standard, sometimes called the "fixed-key" IND-CPA game).

6. **Guess:** $\mathcal{A}$ outputs a bit $b'$.

$\mathcal{A}$ wins the game if $b' = b$.

### Advantage

The **advantage** of $\mathcal{A}$ in breaking IND-CPA is defined as:

$$
\mathsf{Adv}^{\mathsf{ind\text{-}cpa}}_{\Pi}(\mathcal{A}) \;=\; \Bigl| \Pr[b' = b] \;-\; \tfrac{1}{2} \Bigr| \;=\; \tfrac{1}{2}\,\Bigl| \Pr[b' = 1 \mid b = 1] \;-\; \Pr[b' = 1 \mid b = 0] \Bigr|
$$

An equivalent formulation (and the one most common in modern treatments) writes:

$$
\mathsf{Adv}^{\mathsf{ind\text{-}cpa}}_{\Pi}(\mathcal{A}) \;=\; \Bigl| 2 \cdot \Pr[b' = b] \;-\; 1 \Bigr|
$$

### Security Definition

$\Pi$ is **$(t, q, \varepsilon)$-IND-CPA secure** if for all adversaries $\mathcal{A}$ running in time at most $t$ and making at most $q$ queries, we have:

$$
\mathsf{Adv}^{\mathsf{ind\text{-}cpa}}_{\Pi}(\mathcal{A}) \;\leq\; \varepsilon
$$

where $\varepsilon$ is a negligible function in the security parameter $\lambda$.

### Resources consumed by the adversary

- **Time:** $t$ — the running time of $\mathcal{A}$.
- **Query complexity:** $q$ — the number of encryption queries (number of pairs of challenge plaintexts submitted).
- **Advantage:** $\varepsilon$ — the distinguishing advantage, which must be negligible.

---

## 2. INT-CTXT Security (Integrity of Ciphertexts)

### Intuition

INT-CTXT captures the guarantee that an adversary **cannot forge** a valid ciphertext. Even with access to an encryption oracle, the adversary should not be able to produce a ciphertext that decrypts to something other than $\bot$ (i.e., that is "valid") unless it is one she obtained directly from the oracle. In other words, ciphertexts are not only encrypted but also **unforgeable**.

### Formal Game

Let $\Pi = (\mathsf{Gen}, \mathsf{Enc}, \mathsf{Dec})$ be an encryption scheme. The **INT-CTXT ciphertext-forging game** between a challenger and an adversary $\mathcal{A}$ proceeds as follows:

1. **Setup:** The challenger runs $k \leftarrow \mathsf{Gen}(1^\lambda)$ and gives $k$ to $\mathcal{A}$.

2. **Encryption oracle:** $\mathcal{A}$ may adaptively query an encryption oracle $\mathcal{O}(\cdot) = \mathsf{Enc}_k(\cdot)$. For each query $m$, the oracle returns $c \leftarrow \mathsf{Enc}_k(m)$ and records the pair $(m, c)$. Let $C_{\text{seen}}$ be the set of all ciphertexts returned by the oracle.

3. **Forgery attempt:** After receiving responses from the oracle, $\mathcal{A}$ outputs a ciphertext $c^*$.

4. **Verification:** The challenger computes $m^* = \mathsf{Dec}_k(c^*)$.

$\mathcal{A}$ **wins** (i.e., successfully forges) if:

- $m^* \neq \bot$ (the ciphertext decrypts to a valid message), **and**
- $c^* \notin C_{\text{seen}}$ (the ciphertext has **not** been previously returned by the encryption oracle).

### Advantage

The **advantage** of $\mathcal{A}$ in breaking INT-CTXT is:

$$
\mathsf{Adv}^{\mathsf{int\text{-}ctxt}}_{\Pi}(\mathcal{A}) \;=\; \Pr\bigl[\, m^* \neq \bot \;\wedge\; c^* \notin C_{\text{seen}} \,\bigr]
$$

where the probability is over the choice of $k$ and all random coins used by $\mathcal{A}$ and the encryption/decryption algorithms.

### Security Definition

$\Pi$ is **$(t, q, \varepsilon)$-INT-CTXT secure** if for all adversaries $\mathcal{A}$ running in time at most $t$ and making at most $q$ encryption queries, we have:

$$
\mathsf{Adv}^{\mathsf{int\text{-}ctxt}}_{\Pi}(\mathcal{A}) \;\leq\; \varepsilon
$$

where $\varefty$ is a negligible function in $\lambda$.

---

## 3. Security of Authenticated Encryption (AE)

### Combined Security Definition

An **Authenticated Encryption (AE)** scheme $\Pi = (\mathsf{Gen}, \mathsf{Enc}, \mathsf{Dec})$ is secure if it is simultaneously IND-CPA secure and INT-CTXT secure. More precisely, $\Pi$ is **$(t, q, \varepsilon)$-AE secure** if for every adversary $\mathcal{A}$ running in time at most $t$ and making at most $q$ queries:

$$
\mathsf{Adv}^{\mathsf{ae}}_{\Pi}(\mathcal{A}) \;=\; \max\Bigl\{ \mathsf{Adv}^{\mathsf{ind\text{-}cpa}}_{\Pi}(\mathcal{A}),\;\mathsf{Adv}^{\mathsf{int\text{-}ctxt}}_{\Pi}(\mathcal{A}) \Bigr\} \;\leq\; \varepsilon
$$

Equivalently (as in the Bellare–Rogaway formalization), an AE scheme guarantees that **no** efficient adversary can simultaneously break confidentiality (IND-CPA) and integrity (INT-CTXT). In some formulations, the combined advantage is expressed as a single advantage in the "AE security game" (which combines the IND-CPA and INT-CTXT games into one unified distinguishing game), but the above max-formulation makes the two constituent notions explicit.

A key theorem in this area (Bellare and Namprempre, 2000) states that **generic composition** of any IND-CPA secure encryption scheme with any INT-CTXT secure MAC yields an AE scheme. That is:

$$
\mathsf{Adv}^{\mathsf{ae}}_{\Pi}(\mathcal{A}) \;\leq\; \mathsf{Adv}^{\mathsf{ind\text{-}cpa}}_{\Pi_E}(\mathcal{A}_E) \;+\; \mathsf{Adv}^{\mathsf{int\text{-}ctxt}}_{\Pi_M}(\mathcal{A}_M)
$$

where $\mathcal{A}_E$ and $\mathcal{A}_M$ are adversaries constructed from $\mathcal{A}$ with at most the same resources.

### Resources Consumed by the Adversary

For an AE scheme to be secure, it must hold that for all adversaries $\mathcal{A}$:

| Resource | Constraint |
|---|---|
| **Time** | $\leq t$ (polynomial in $\lambda$) |
| **Encryption queries** | $\leq q$ (polynomial in $\lambda$) |
| **Advantage (IND-CPA)** | $\leq \varepsilon(\lambda)$, where $\varepsilon$ is negligible |
| **Advantage (INT-CTXT)** | $\leq \varepsilon(\lambda)$, where $\varepsilon$ is negligible |

In other words, **an AE scheme is secure** if and only if:

1. **Confidentiality:** No PPT adversary can distinguish encryptions of two chosen messages with non-negligible advantage beyond $1/2$ (i.e., $\mathsf{Adv}^{\mathsf{ind\text{-}cpa}}_{\Pi}(\mathcal{A})$ is negligible in $\lambda$).

2. **Integrity/Unforgeability:** No PPT adversary can produce a valid ciphertext for a message it has not previously queried, with non-negligible probability (i.e., $\mathsf{Adv}^{\mathsf{int\text{-}ctxt}}_{\Pi}(\mathcal{A})$ is negligible in $\lambda$).

Both conditions must hold simultaneously for the scheme to qualify as a secure Authenticated Encryption scheme.
