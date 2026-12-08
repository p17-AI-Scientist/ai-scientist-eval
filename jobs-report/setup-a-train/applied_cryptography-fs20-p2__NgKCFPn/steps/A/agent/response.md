

# Question A: IND-CPA and INT-CTXT Security Notions

Let $\Pi = (\text{Gen}, \text{Enc}, \text{Dec})$ be an encryption scheme where $\text{Gen}(1^\lambda) \rightarrow K$, $\text{Enc}_K(m) \rightarrow c$, and $\text{Dec}_K(c) \rightarrow m \text{ or } \bot$.

## 1. IND-CPA Security (Indistinguishability under Chosen Plaintext Attacks)

### Game Definition
The IND-CPA security of $\Pi$ is defined by the following experiment between a probabilistic polynomial-time (PPT) adversary $\mathcal{A}$ and a challenger:

1. **Setup:** The challenger computes $K \leftarrow \text{Gen}(1^\lambda)$ and chooses a uniform bit $b \xleftarrow{\$} \{0,1\}$.
2. **Challenge Phase:** $\mathcal{A}$ adaptively submits pairs of plaintexts $(m_{i,0}, m_{i,1})$ to a challenge oracle, where $|m_{i,0}| = |m_{i,1}|$ for all queries $i=1,\dots,q$.
3. **Response:** The challenger returns $c_i \leftarrow \text{Enc}_K(m_{i,b})$ for each query.
4. **Guess:** $\mathcal{A}$ outputs a bit $b'$.
5. **Outcome:** The experiment returns $1$ if $b' = b$, and $0$ otherwise.

*Diagrammatic representation:*
```
Challenger                          Adversary 𝒜
   │                                   │
   ├─ K ← Gen(1^λ), b ← {0,1} ────────►│
   │                                   │
   │◄── (m_{i,0}, m_{i,1}) ────────────┤  (for i = 1..q)
   ├─ c_i ← Enc_K(m_{i,b}) ───────────►│
   │                                   │
   │                                   │◄── b'
   └───────────────────────────────────┘
   Returns 1 iff b' = b
```

### Adversary's Advantage
The IND-CPA advantage of $\mathcal{A}$ against $\Pi$ is defined as:
$$
\text{Adv}_{\Pi}^{\text{ind-cpa}}(\mathcal{A}) = \left| \Pr\left[\text{Exp}_{\Pi}^{\text{ind-cpa}}(\mathcal{A}) = 1\right] - \frac{1}{2} \right|
$$

### Security Definition
$\Pi$ is **IND-CPA secure** if for all PPT adversaries $\mathcal{A}$, $\text{Adv}_{\Pi}^{\text{ind-cpa}}(\mathcal{A})$ is negligible in the security parameter $\lambda$.

---

## 2. INT-CTXT Security (Integrity of Ciphertexts)

### Game Definition
The INT-CTXT security of $\Pi$ is defined by the following experiment between a PPT adversary $\mathcal{A}$ and a challenger:

1. **Setup:** The challenger computes $K \leftarrow \text{Gen}(1^\lambda)$.
2. **Oracle Access:** $\mathcal{A}$ is granted black-box access to:
   - An encryption oracle $\mathcal{O}_{\text{enc}}(\cdot)$ that returns $\text{Enc}_K(\cdot)$.
   - A decryption oracle $\mathcal{O}_{\text{dec}}(\cdot)$ that returns $\text{Dec}_K(\cdot)$ (or $\bot$ on invalid ciphertexts).
3. **Forgery Phase:** $\mathcal{A}$ outputs a candidate forgery pair $(c^*, m^*)$.
4. **Verification:** The game returns $1$ if $\text{Dec}_K(c^*) = m^* \neq \bot$ **and** $c^*$ was never previously queried to $\mathcal{O}_{\text{dec}}$. Otherwise, it returns $0$.

*Diagrammatic representation:*
```
Challenger                          Adversary 𝒜
   │                                   │
   ├─ K ← Gen(1^λ) ───────────────────►│
   │                                   │
   │◄── m ─────────────────────────────┤  query 𝒪_enc
   ├─ c ← Enc_K(m) ───────────────────►│
   │                                   │
   │◄── c_i ───────────────────────────┤  query 𝒪_dec
   ├─ m_i or ⊥ ───────────────────────►│
   │                                   │
   │                                   │◄── (c*, m*)
   └───────────────────────────────────┘
   Returns 1 iff Dec_K(c*)=m*≠⊥ ∧ c* ∉ Queries(𝒪_dec)
```

### Adversary's Advantage
The INT-CTXT advantage of $\mathcal{A}$ against $\Pi$ is defined as the probability that the adversary successfully forges a valid ciphertext:
$$
\text{Adv}_{\Pi}^{\text{int-ctxt}}(\mathcal{A}) = \Pr\left[\text{Exp}_{\Pi}^{\text{int-ctxt}}(\mathcal{A}) = 1\right]
$$

### Security Definition
$\Pi$ is **INT-CTXT secure** if for all PPT adversaries $\mathcal{A}$, $\text{Adv}_{\Pi}^{\text{int-ctxt}}(\mathcal{A})$ is negligible in $\lambda$.

---

## 3. AE Security and Resource Constraints

### Security Definition
An Authenticated Encryption (AE) scheme $\Pi$ is considered secure if it satisfies both IND-CPA and INT-CTXT security simultaneously. By the generic composition theorem, an adversary breaking AE security can be reduced to either an IND-CPA or INT-CTXT adversary. Thus, $\Pi$ is AE-secure if:
$$
\text{Adv}_{\Pi}^{\text{ae}}(\mathcal{A}) \leq \text{Adv}_{\Pi}^{\text{ind-cpa}}(\mathcal{A}) + \text{Adv}_{\Pi}^{\text{int-ctxt}}(\mathcal{A}) \leq \text{negl}(\lambda)
$$
for all PPT adversaries $\mathcal{A}$, where $\text{negl}(\lambda)$ denotes a negligible function.

### Resource Constraints
Security is formally quantified relative to the resources consumed by the adversary during the attack. An AE scheme is secure if the adversary's advantage is negligible as a function of the security parameter $\lambda$, given the following bounds on $\mathcal{A}$'s resources:
- **Running time:** $t(\lambda)$ (typically polynomial in $\lambda$)
- **Encryption queries:** $q_E(\lambda)$
- **Decryption queries:** $q_D(\lambda)$
- **Total query length:** $L(\lambda)$ (sum of bit-lengths of all plaintexts and ciphertexts queried)

Formally, $\Pi$ is AE-secure if for all adversaries $\mathcal{A}$ running in time at most $t$, making at most $q_E$ encryption queries and $q_D$ decryption queries with total length bounded by $L$, we have:
$$
\text{Adv}_{\Pi}^{\text{ae}}(t, q_E, q_D, L, \lambda) \leq \text{negl}(\lambda)
$$
If the advantage exceeds a negligible bound for any polynomial $t, q_E, q_D, L$, the scheme is deemed insecure under realistic resource constraints.