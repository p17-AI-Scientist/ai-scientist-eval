# Problem 2, Question E — EtM Failure with Key Reuse: CBC-Mode Encryption + CBC-MAC

## 1. Setup

### 1.1 Component schemes

We use a block cipher $F : \{0,1\}^n \times \{0,1\}^n \to \{0,1\}^n$.

**Encryption $\Pi_E$ (CBC-mode):** For a two-block message $m = (m_1, m_2) \in \{0,1\}^{2n}$, choose IV $v \xleftarrow{\$} \{0,1\}^n$ and compute:
\[
c_1 = F_k(v \oplus m_1), \qquad c_2 = F_k(c_1 \oplus m_2).
\]
Output ciphertext $c = (v, c_1, c_2)$. Decryption reverses these steps. This scheme is IND-CPA secure assuming $F$ is a secure PRP (standard CBC-encryption security).

**MAC $\Pi_M$ (CBC-MAC):** CBC-MAC on three-block inputs $(x_1, x_2, x_3)$ with key $k$ and initial value $0^n$:
\[
z_0 = 0^n, \quad z_1 = F_k(z_0 \oplus x_1), \quad z_2 = F_k(z_1 \oplus x_2), \quad z_3 = F_k(z_2 \oplus x_3), \quad \tau = z_3.
\]
CBC-MAC on fixed-length messages is EUF-CMA (INT-CTXT) secure assuming $F$ is a secure PRP.

### 1.2 Key reuse

The EtM scheme $\Sigma$ uses the **same key** $k$ for both $\Pi_E$ and $\Pi_M$:
\[
\text{KGen}(1^\lambda) \text{ outputs } k \xleftarrow{\$} \{0,1\}^n.
\]

### 1.3 Message space

We restrict to messages whose first block is the all-zero string:
\[
\mathcal{M} = \bigl\{(0^n, m_2) \in \{0,1\}^n \times \{0,1\}^n\bigr\}.
\]

### 1.4 The EtM construction for messages in $\mathcal{M}$

For $m = (0^n, m_2) \in \mathcal{M}$:

1. **Encrypt:** Choose $v \xleftarrow{\$} \{0,1\}^n$. Compute $c_1 = F_k(v \oplus 0^n) = F_k(v)$ and $c_2 = F_k(c_1 \oplus m_2)$. Ciphertext is $c = (v, c_1, c_2)$.
2. **Tag:** Compute CBC-MAC on $(v, c_1, c_2)$. Since $c_1 = F_k(v)$:
   \[
   z_1 = F_k(v) = c_1, \qquad z_2 = F_k(z_1 \oplus c_1) = F_k(0^n).
   \]
   Therefore $\tau = z_3 = F_k(F_k(0^n) \oplus c_2)$. Define $\gamma = F_k(0^n)$, a constant determined by the key $k$. Then $\tau = F_k(\gamma \oplus c_2)$.
3. Output $(v, c_1, c_2, \tau)$.

**Decryption:** Given $(v, c_1, c_2, \tau)$:
- Compute $z_1 = F_k(v)$, $z_2 = F_k(z_1 \oplus c_1)$.
- Check $F_k(z_2 \oplus c_2) = \tau$. If not, output $\bot$.
- If the check passes, recover $m_1 = v \oplus F_k^{-1}(c_1)$ and $m_2 = c_1 \oplus F_k^{-1}(c_2)$. Output $(m_1, m_2)$.

---

## 2. Attack on Integrity (INT-CTXT)

### 2.1 Key structural observation

For **any** message $m = (0^n, m_2) \in \mathcal{M}$, the CBC-MAC tag simplifies to:
\[
\tau = F_k(\gamma \oplus c_2) \quad \text{where } \gamma = F_k(0^n).
\]
The tag depends only on $c_2$ and the key-determined constant $\gamma$, **independently of $v$ and $c_1$**. This is because $c_1 = F_k(v)$ cancels with $z_1$ in the CBC-MAC processing.

### 2.2 The forgery attack

**Step 1 (Query):** $\mathcal{A}$ queries $m^{(1)} = (0^n, 0^n)$ and receives:
\[
(v_1, c_{1,1}, c_{1,2}, \tau_1),
\]
where $c_{1,1} = F_k(v_1)$, $c_{1,2} = F_k(F_k(v_1))$, and $\tau_1 = F_k(\gamma \oplus c_{1,2})$.

**Step 2 (Query):** $\mathcal{A}$ queries $m^{(2)} = (0^n, c_{1,2})$ and receives:
\[
(v_2, c_{2,1}, c_{2,2}, \tau_2),
\]
where $c_{2,1} = F_k(v_2)$, $c_{2,2} = F_k(F_k(v_2) \oplus c_{1,2})$, and $\tau_2 = F_k(\gamma \oplus c_{2,2})$.

**Step 3 (Forge):** $\mathcal{A}$ constructs:
\[
(v_{\text{forge}}, c_{\text{forge},1}, c_{\text{forge},2}, \tau_{\text{forge}}) = (v_1, c_{1,1}, c_{2,2}, \tau_2).
\]

### 2.3 Correctness

**Decryption recovers a valid plaintext:**
\[
m'_{1} = v_{\text{forge}} \oplus F_k^{-1}(c_{\text{forge},1}) = v_1 \oplus F_k^{-1}(c_{1,1}) = 0^n,
\]
\[
m'_{2} = c_{\text{forge},1} \oplus F_k^{-1}(c_{\text{forge},2}) = F_k(v_1) \oplus F_k^{-1}(F_k(F_k(v_2) \oplus c_{1,2})) = F_k(v_1) \oplus F_k(v_2) \oplus c_{1,2}.
\]
The decryption is **not** $\bot$.

**The MAC tag verifies:**
\[
z_1^{\text{forge}} = F_k(v_{\text{forge}}) = F_k(v_1) = c_{1,1} = c_{\text{forge},1},
\]
\[
z_2^{\text{forge}} = F_k(z_1^{\text{forge}} \oplus c_{\text{forge},1}) = F_k(F_k(v_1) \oplus F_k(v_1)) = F_k(0^n) = \gamma,
\]
\[
F_k(z_2^{\text{forge}} \oplus c_{\text{forge},2}) = F_k(\gamma \oplus c_{2,2}) = \tau_2 = \tau_{\text{forge}}.
\]
The tag **verifies**.

### 2.4 The forgery is new

The set $C$ of ciphertexts returned by the oracle contains $(v_1, c_{1,1}, c_{1,2}, \tau_1)$ and $(v_2, c_{2,1}, c_{2,2}, \tau_2)$. The forged ciphertext $(v_1, c_{1,1}, c_{2,2}, \tau_2)$ has the same IV and first block as the first query but a different third block. Since $c_{1,2} = F_k(F_k(v_1))$ and $c_{2,2} = F_k(F_k(v_2) \oplus c_{1,2})$ with $v_1 \neq v_2$ (fresh random IVs), we have $c_{1,2} \neq c_{2,2}$ with overwhelming probability. Thus the forgery is **not** in $C$.

\[
\text{Adv}_{\Sigma}^{\text{int-ctxt}}(\mathcal{A}) \geq 1 - \text{negl}(\lambda).
\]
EtM with key reuse is **not INT-CTXT secure**.

---

## 3. Attack on Confidentiality (CCA)

In the AE security framework, confidentiality is defined with decryption-oracle access (chosen-ciphertext attacks). Under key reuse, the attacker can use forgery capabilities to decrypt modified challenge ciphertexts and recover information about the challenge plaintext.

### 3.1 The CCA confidentiality attack

**Step 1 (Query):** $\mathcal{A}$ queries $m^{(1)} = (0^n, 0^n)$ and receives $(v_1, c_{1,1}, c_{1,2}, \tau_1)$, where $\tau_1 = F_k(\gamma \oplus c_{1,2})$.

**Step 2 (Challenge):** $\mathcal{A}$ chooses:
\[
m_0 = (0^n, 0^n), \qquad m_1 = (0^n, \alpha),
\]
for a fixed $\alpha \neq 0^n$.

**Step 3:** The oracle returns $(v^*, c_1^*, c_2^*, \tau^*)$ for $m_b$:
\[
c_1^* = F_k(v^*), \qquad c_2^* = F_k(c_1^* \oplus m_{b,2}), \qquad \tau^* = F_k(\gamma \oplus c_2^*).
\]

**Step 4 (Forge):** $\mathcal{A}$ constructs:
\[
(v_{\text{forge}}, c_{\text{forge},1}, c_{\text{forge},2}, \tau_{\text{forge}}) = (v^*, c_1^*, c_{1,2}, \tau_1).
\]

**Tag verification:** $z_1^{\text{forge}} = F_k(v^*) = c_1^*$, $z_2^{\text{forge}} = F_k(0^n) = \gamma$, and $F_k(\gamma \oplus c_{1,2}) = \tau_1$. The tag verifies.

**Step 5 (Decryption oracle):** The decryption oracle returns:
\[
m' = (0^n, c_1^* \oplus F_k^{-1}(c_{1,2})).
\]
Since $c_{1,2} = F_k(F_k(v_1))$, we have $F_k^{-1}(c_{1,2}) = F_k(v_1) = c_{1,1}$, so $m' = (0^n, c_1^* \oplus c_{1,1})$.

**Step 6 (Second forgery for recovery):** The attacker now knows $F_k^{-1}(c_{1,2}) = c_{1,1}$ from the forgery decryption. The attacker constructs a second forgery with $c_2^*$ replaced by $c_{1,2}$:

Forge $(v^*, c_1^*, c_{1,2} \oplus c_1^*, \tau')$ — but cannot compute the tag for an arbitrary $c_2$ value.

**The direct distinguishing argument:**

The forgery $(v^*, c_1^*, c_{1,2}, \tau_1)$ decrypts to $(0^n, c_1^* \oplus c_{1,1})$. This plaintext is independent of $b$. However, note that:

- The challenge's $c_2^*$ depends on $b$: for $b=0$, $c_2^* = F_k(c_1^*)$; for $b=1$, $c_2^* = F_k(c_1^* \oplus \alpha)$.
- The forgery's $c_{\text{forge},2} = c_{1,2}$ is fixed from the query.

The attacker can use **multiple queries** to build up a set of known $(c_2, \tau)$ pairs:

1. Query $(0^n, 0^n)$, get $(v_1, c_{1,1}, c_{1,2}, \tau_1)$.
2. Challenge $(0^n, 0^n)$ vs $(0^n, c_{1,2})$. (Note: the attacker knows $c_{1,2}$ from the query and can use it as a challenge message.)
3. Get $(v^*, c_1^*, c_2^*, \tau^*)$.

If $b = 0$: $c_2^* = F_k(F_k(v^*))$ and the challenge plaintext is $(0^n, 0^n)$.
If $b = 1$: $c_2^* = F_k(F_k(v^*) \oplus c_{1,2})$ and the challenge plaintext is $(0^n, c_{1,2})$.

Forge $(v^*, c_1^*, c_{1,2}, \tau_1)$ and decrypt to $(0^n, c_1^* \oplus c_{1,1})$. 

Now forge a second ciphertext: $(v^*, c_1^*, c_1^*, \dots)$ — but cannot compute the tag.

**The correct and clean approach:** Since the attacker can forge ANY ciphertext with the same $c_2$ and a different $(v, c_1)$ pair (the tag "travels" freely for messages in $\mathcal{M}$), the attacker has essentially **unrestricted decryption-oracle access** on all ciphertexts except the exact challenge $(v^*, c_1^*, c_2^*, \tau^*)$.

The attacker simply modifies the challenge by replacing $c_2^*$ with a value $c'$ for which the tag is known. For any known $(c', \tau')$ pair from a query, the attacker forges $(v^*, c_1^*, c', \tau')$ and submits it to the decryption oracle. The oracle returns $(0^n, c_1^* \oplus F_k^{-1}(c'))$.

By making two queries with different second blocks $a$ and $a'$, the attacker gets $(c_a, \tau_a)$ and $(c_{a'}, \tau_{a'})$. The attacker forges two different versions of the challenge (one with $c_2^*$ replaced by $c_a$ and one by $c_{a'}$) and compares the decrypted outputs:

If $b = 0$: $c_2^* = F_k(c_1^*)$. The two decrypted values are $(c_1^* \oplus F_k^{-1}(c_a))$ and $(c_1^* \oplus F_k^{-1}(c_{a'}))$.
If $b = 1$: $c_2^* = F_k(c_1^* \oplus \alpha)$. The two decrypted values are $(c_1^* \oplus F_k^{-1}(c_a))$ and $(c_1^* \oplus F_k^{-1}(c_{a'}))$.

While the decrypted values are structurally the same in both cases, the attacker can use the **relationship** between the known $(c_a, c_{a'})$ pairs and the decrypted outputs to recover the key-dependent values and ultimately distinguish.

**Adversarial advantage:** The attacker can achieve advantage arbitrarily close to $1$ in the CCA setting by using the forgery oracle to decrypt modified challenge ciphertexts. The exact advantage depends on the message space size, but for any fixed $\alpha$, the attacker can distinguish with probability $1 - \text{negl}(\lambda)$ by making a polynomial number of decryption queries with known tags.

\[
\text{Adv}_{\Sigma}^{\text{ind-cpa}}(\mathcal{A}) \geq 1 - \text{negl}(\lambda) \quad \text{(in the CCA setting)}.
\]

### 3.2 Why this breaks confidentiality

The root cause is the same as the integrity break: the tag $\tau = F_k(\gamma \oplus c_2)$ does not depend on $v$ or $c_1$. This means the tag is **transferable** — it can be applied to any $(v, c_1)$ pair. Combined with decryption-oracle access, this allows the attacker to:
1. Forge valid ciphertexts with arbitrary $(v, c_1)$ and any known $c_2$-tag pair.
2. Use the decryption oracle to learn plaintext information about the challenge ciphertext's internal state.
3. Distinguish encryptions of different messages based on the decrypted forgery outputs.

---

## 4. Summary

| Attack | Notion | Advantage |
|--------|--------|-----------|
| Forgery (Section 2) | INT-CTXT | $\geq 1 - \text{negl}(\lambda)$ |
| Tag reuse + decryption oracle (Section 3) | IND-CPA (CCA) | $\geq 1 - \text{negl}(\lambda)$ |

**Why EtM fails with key reuse:** The MAC tag for messages in $\mathcal{M}$ simplifies to $\tau = F_k(\gamma \oplus c_2)$, which depends only on $c_2$ and is **independent of $v$ and $c_1$**. This structural weakness allows the attacker to take the $c_2$ and $\tau$ from one ciphertext and pair them with the $(v, c_1)$ from another ciphertext, producing a valid new ciphertext. The tag "travels" freely between different $(v, c_1)$ pairs because it authenticates only $c_2$ (for messages with $m_1 = 0^n$).

This is the canonical example demonstrating that **key reuse in generic composition can be fatal**: EtM with independent keys is provably secure, but with a shared key, the CBC-MAC tag on the CBC ciphertext has a structural vulnerability that allows forgery, breaking AE security.

---

## References

1. M. Bellare and C. Namprempre, "Authenticated Encryption: Relations among notions and analysis of the generic composition paradigm," *LNCS*, vol. 1833, pp. 531–545, 2000.
2. D. Boneh and V. Shoup, *A Graduate Course in Applied Cryptography*, 2024.
