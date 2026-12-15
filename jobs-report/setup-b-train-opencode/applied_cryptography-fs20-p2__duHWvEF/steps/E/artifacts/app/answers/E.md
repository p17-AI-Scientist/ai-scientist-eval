# Problem 2E: EtM with Same Key for CBC-Enc and CBC-MAC Fails AE Security

## 1. The EtM Construction with Shared Key

Let $\Pi_E$ be CBC-mode encryption and $\Pi_M$ be CBC-MAC, both using the **same key** $k$ over a block cipher $P_k : \{0, 1\}^\ell \to \{0, 1\}^\ell$ (e.g., AES with key $k$).

**CBC-Encryption** ($\mathsf{Enc}_k$):
- Input: nonce/IV $IV \in \{0, 1\}^\ell$ and single-block message $m \in \{0, 1\}^\ell$.
- Compute $C = P_k(m \oplus IV)$.
- Output ciphertext $C$.

**CBC-MAC** ($\mathsf{Tag}_k$):
- Input: two-block message $(IV, C)$ where $IV, C \in \{0, 1\}^\ell$.
- $T_1 = P_k(IV \oplus 0^\ell) = P_k(IV)$, and $T_2 = P_k(C \oplus T_1) = P_k(C \oplus P_k(IV))$.
- Output tag $\tau = T_2 = P_k(C \oplus P_k(IV))$.

**EtM with shared key $k$:**
- $\mathsf{Enc}_{EtM}(IV, m)$: Compute $C = \mathsf{Enc}_k(IV, m)$. Compute $\tau = \mathsf{Tag}_k(IV, C)$. Output $(IV, C, \tau)$.
- $\mathsf{Dec}_{EtM}(IV, C, \tau)$: Verify $\tau = \mathsf{Tag}_k(IV, C)$. If valid, compute $m = P_k^{-1}(C \oplus IV)$.

**Message space:** $\mathcal{M} = \{0, 1\}^\ell$ (single-block messages). The nonce/IV is $n \in \{0, 1\}^\ell$. The output of encryption is $(n, C, \tau)$ with $C, \tau \in \{0, 1\}^\ell$.

---

## 2. Attack on INT-CTXT (Integrity)

We show that the EtM construction is **not INT-CTXT secure** — the adversary can forge valid ciphertexts with probability 1.

### 2.1 Attack

**Step 1 (Learn the constant tag):** $\mathcal{A}$ queries the encryption oracle on message $m = 0^\ell$ with nonce $n_1$, and receives $(n_1, C_1, \tau_1)$ where:
$$C_1 = P_k(0^\ell \oplus n_1) = P_k(n_1),$$
$$\tau_1 = P_k(C_1 \oplus P_k(n_1)) = P_k(P_k(n_1) \oplus P_k(n_1)) = P_k(0^\ell).$$

**The tag is the constant $\beta = P_k(0^\ell)$**, independent of the nonce and the ciphertext.

**Step 2 (Forge):** $\mathcal{A}$ chooses a fresh nonce $n_2$ (distinct from $n_1$) and constructs:
$$C_2' = P_k(0^\ell \oplus n_2) = P_k(n_2).$$

$\mathcal{A}$ outputs the forgery $(n_2, C_2', \tau_1)$, i.e., using the **same tag** $\beta = P_k(0^\ell)$ from Step 1.

**Step 3 (Verification succeeds):** The verifier checks:
$$\mathsf{Vfy}(C_2', \tau_1) = [P_k(C_2' \oplus P_k(n_2)) \stackrel{?}{=} \tau_1].$$
Since $C_2' = P_k(n_2)$, the left side is $P_k(P_k(n_2) \oplus P_k(n_2)) = P_k(0^\ell) = \beta = \tau_1$. **Verification passes.**

**Freshness:** The original ciphertext $C_1 = P_k(n_1)$ was produced under nonce $n_1$. The forged ciphertext $C_2' = P_k(n_2)$ is under nonce $n_2 \neq n_1$, so the pair $(n_2, C_2')$ is **fresh** — it was never output by the encryption oracle under nonce $n_2$.

### 2.2 Advantage

This attack succeeds with probability **1** using only **2 encryption oracle queries**. The INT-CTXT advantage is:
$$\mathsf{Adv}^{\text{int-ctxt}}(\mathcal{A}) = 1.$$

This is far from negligible, so the scheme is **not INT-CTXT secure**.

---

## 3. Attack on IND-CPA (Confidentiality)

We show that the EtM construction is **not IND-CPA secure**.

### 3.1 Attack

**Step 1 (Learn the constant tag):** $\mathcal{A}$ queries the encryption oracle on $m = 0^\ell$ with nonce $n$, receiving $(n, C = P_k(n), \tau = P_k(0^\ell))$. Let $\beta = P_k(0^\ell) = \tau$.

**Step 2 (Challenge):** $\mathcal{A}$ submits the challenge pair:
- $m_0 = 0^\ell$
- $m_1 = \gamma$ for some fixed $\gamma \neq 0^\ell$.

The challenge oracle picks $b \in \{0, 1\}$ and returns $(n^*, C^*, \tau^*)$ where:
- $C^* = P_k(m_b \oplus n^*)$,
- $\tau^* = P_k(C^* \oplus P_k(n^*))$.

**Step 3 (Distinguish):**
- **If $b = 0$:** $C^* = P_k(0^\ell \oplus n^*) = P_k(n^*)$, so $\tau^* = P_k(P_k(n^*) \oplus P_k(n^*)) = P_k(0^\ell) = \beta$.
- **If $b = 1$:** $C^* = P_k(\gamma \oplus n^*)$, so $\tau^* = P_k(P_k(\gamma \oplus n^*) \oplus P_k(n^*))$. This equals $\beta = P_k(0^\ell)$ only if $P_k(\gamma \oplus n^*) \oplus P_k(n^*) = 0^\ell$, i.e., $P_k(\gamma \oplus n^*) = P_k(n^*)$, i.e., $\gamma \oplus n^* = n^*$, i.e., $\gamma = 0^\ell$ — a contradiction.

Since $P_k$ is a permutation, $\tau^* = \beta$ if and only if $b = 0$ (with probability 1 when $b = 0$, and probability 0 when $b = 1$).

**Step 4 (Decision):**
- If $\tau^* = \beta$, output $b' = 0$.
- If $\tau^* \neq \beta$, output $b' = 1$.

### 3.2 Advantage

$$\mathsf{Adv}^{\text{ind-cpa}}(\mathcal{A}) = \bigl| \Pr[\tau^* = \beta \mid b = 1] - \Pr[\tau^* = \beta \mid b = 0] \bigr| = \bigl| 0 - 1 \bigr| = 1.$$

The adversary wins with probability 1 using only **1 encryption query** plus **1 challenge pair**. The scheme is **not IND-CPA secure**.

---

## 4. Component Security

The component schemes **individually** meet their required security notions under standard assumptions:

- **CBC-encryption** (with unique IVs per message) is IND-CPA secure assuming $P_k$ is a secure PRP (the PRP–PRF switch lemma).
- **CBC-MAC** for **fixed-length** (single-block) messages is SUF-CMA secure assuming $P_k$ is a secure PRP.

The vulnerability arises **only** from key reuse between the two components. When the same key $k$ is used, the algebraic relationship $\tau = P_k(C \oplus P_k(n))$ combined with $C = P_k(m \oplus n)$ creates cross-layer dependencies that allow both forgeries and plaintext recovery.

---

## 5. Summary

| Notion | Attack | Advantage | Queries |
|--------|--------|-----------|---------|
| INT-CTXT | Forge $C' = P_k(n_2)$ with tag $\tau = P_k(0^\ell)$ learned from encrypting $m = 0^\ell$ | $1$ | 2 |
| IND-CPA | Compare challenge tag to learned $P_k(0^\ell)$ from $m = 0^\ell$ | $1$ | 1 |

Both advantages equal 1 (deterministic success). The scheme provides **no confidentiality and no integrity** under shared keys.

---

*End of Answer.*
