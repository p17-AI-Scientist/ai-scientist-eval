

output
### Definitions of the Component Schemes

We define the symmetric encryption scheme $\Pi_E$ and the MAC scheme $\Pi_M$ based on a block cipher $E: \{0,1\}^k \times \{0,1\}^n \to \{0,1\}^n$. We assume a **key reuse** scenario where both schemes use the same key $K$.

1.  **CBC Encryption ($\Pi_E$):**
    *   **Encryption:** To encrypt a two-block message $m = m_1 \| m_2$, choose a random IV $\in \{0,1\}^n$.
        $$C_1 = E_K(m_1 \oplus IV)$$
        $$C_2 = E_K(m_2 \oplus C_1)$$
        The ciphertext is $C = C_1 \| C_2$.
    *   **Decryption:** Compute $m_1 = D_K(C_1) \oplus IV$ and $m_2 = D_K(C_2) \oplus C_1$.

2.  **CBC-MAC ($\Pi_M$):**
    *   **Tagging:** To compute a tag for a two-block input $x = x_1 \| x_2$:
        $$T_1 = E_K(x_1 \oplus 0^n)$$
        $$T_2 = E_K(x_2 \oplus T_1)$$
        The tag is $t = T_2$.
    *   **Verification:** Verify $t \stackrel{?}{=} E_K(x_2 \oplus E_K(x_1))$.

**Composed Scheme ($\Pi_{\text{EtM}}$):**
The EtM construction encrypts the message first, then computes the MAC over the resulting ciphertext.
*   **Key Generation:** Sample $K$.
*   **Encryption:** Input $m$. Compute $C = \text{Enc}_K(m)$. Compute $t = \text{Tag}_K(C)$. Output $(C, t)$.
*   **Decryption:** Input $(C, t)$. Verify $t$. If valid, $m = \text{Dec}_K(C)$.

**Message Space:**
We restrict the message space to $\mathcal{M} = \{0,1\}^{2n}$ (messages consisting of exactly two $n$-bit blocks). This ensures the underlying CBC-MAC is secure for fixed-length inputs.

---

### Failure of Confidentiality (IND-CPA)

We show that an adversary $\mathcal{A}$ can distinguish encryptions with advantage close to 1.

**Observation:**
Consider a message $m = m_1 \| m_2$ where the second block $m_2 = 0^n$.
1.  $C_1 = E_K(m_1 \oplus IV)$.
2.  $C_2 = E_K(0^n \oplus C_1) = E_K(C_1)$.
3.  The MAC tag is computed as:
    $$t = E_K(C_2 \oplus E_K(C_1))$$
    Substituting $C_2 = E_K(C_1)$:
    $$t = E_K(E_K(C_1) \oplus E_K(C_1)) = E_K(0^n)$$
    
    Thus, for any message ending in $0^n$, the tag is the constant value $E_K(0^n)$, independent of $m_1$ and $IV$.

**Attack:**
1.  **Learning Phase:** $\mathcal{A}$ queries the encryption oracle with $m_{query} = 0^n \| 0^n$. It receives $(C_q, t_q)$. $\mathcal{A}$ sets $T_{zero} \leftarrow t_q$. We know $T_{zero} = E_K(0^n)$.
2.  **Challenge Phase:** $\mathcal{A}$ submits two challenge messages $m_0 = 0^n \| 0^n$ and $m_1 = 0^n \| 1^n$.
3.  **Guess:** $\mathcal{A}$ receives the challenge ciphertext and tag $(C^*, t^*)$.
    *   If $t^* = T_{zero}$, $\mathcal{A}$ outputs $b' = 0$.
    *   Otherwise, $\mathcal{A}$ outputs $b' = 1$.
    *   *(Reasoning: If $b=0$, $m_0$ ends in 0, so $t^*$ must be $E_K(0^n)$. If $b=1$, $m_1$ ends in $1^n$, so $C_2 = E_K(1^n \oplus C_1) \neq E_K(C_1)$, implying $t^* \neq E_K(0^n)$.)*

**Advantage:**
$$ \text{Adv}_{\Pi_{\text{EtM}}}^{\text{ind-cpa}}(\mathcal{A}) = 1 $$

---

### Failure of Integrity (INT-CTXT)

We show that an adversary $\mathcal{B}$ can forge a valid ciphertext-tag pair for a new message with high probability.

**Attack:**
1.  **Query:** $\mathcal{B}$ queries the encryption oracle with $m = 0^n \| 0^n$.
    It receives $(C_1, C_2, t)$.
    From the observation above, we know that $t = E_K(0^n)$ and that the internal state satisfies $C_2 = E_K(C_1)$.
2.  **Forgery:** $\mathcal{B}$ selects a random block $X \in \{0,1\}^n$ such that $X \neq C_1$ (ensuring the new ciphertext is likely unseen).
    $\mathcal{B}$ constructs a candidate ciphertext $C^* = X \| E_K(X)$.
    $\mathcal{B}$ sets the tag $t^* = t = E_K(0^n)$.
3.  **Submission:** $\mathcal{B}$ outputs $(C^*, t^*)$.

**Verification:**
The verifier computes the tag for $C^* = (X, Y)$ where $Y = E_K(X)$:
$$ \text{Computed Tag} = E_K(Y \oplus E_K(X)) = E_K(E_K(X) \oplus E_K(X)) = E_K(0^n) $$
Since $\mathcal{B}$ set $t^* = E_K(0^n)$, the tag is valid.
The ciphertext $C^*$ was not queried because the second block of the query was $E_K(C_1)$ while the second block of the forgery is $E_K(X)$. Since $X$ is chosen randomly and $X \neq C_1$, the probability that $E_K(X) = E_K(C_1)$ is negligible ($1/2^n$).

**Advantage:**
$$ \text{Adv}_{\Pi_{\text{EtM}}}^{\text{int-ctxt}}(\mathcal{B}) \approx 1 $$