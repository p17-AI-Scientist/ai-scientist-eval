

### Definition of Generic Security

In the context of Authenticated Encryption (AE) composition, **generic security** refers to the property that the security of the combined scheme is guaranteed solely based on the security of its underlying components (the encryption scheme and the MAC scheme), without relying on any specific internal properties or implementations of those components.

Formally, a composition method is generically secure if, for **any** symmetric encryption scheme $\Pi_E$ that satisfies IND-CPA security and **any** MAC scheme $\Pi_M$ that satisfies INT-CTXT security, the resulting composed AE scheme is secure (specifically, IND-CPA and INT-CTXT secure). This implies that there must exist a reductionist proof showing that any adversary breaking the composition can be used to break one of the underlying primitives.

---

### Demonstration that E&M is Not Generically Secure

To demonstrate that **Encrypt-and-MAC (E&M)** is not generically secure, we must construct a counter-example: a pair of schemes $(\Pi_E, \Pi_M)$ such that $\Pi_E$ is IND-CPA secure, $\Pi_M$ is INT-CTXT secure, but the E&M composition fails to be IND-CPA secure.

The failure arises because E&M computes the MAC tag directly on the plaintext. Standard MAC security (INT-CTXT) only requires that an adversary cannot forge a valid tag for a new message; it does **not** require that the tag hides information about the message (i.e., the MAC does not necessarily need to be a Pseudorandom Function). Therefore, we can construct a secure MAC that leaks information about the message, breaking the confidentiality of E&M.

#### 1. Counter-Example Construction

Let $\Pi_M = (\text{Gen}_M, \text{Tag}, \text{Vfy})$ be any standard secure MAC (e.g., HMAC). We construct a modified MAC scheme $\Pi'_M = (\text{Gen}_M, \text{Tag}', \text{Vfy}')$ as follows:

*   **Tag Algorithm (`Tag'`):** On input key $k$ and message $m$, compute $t \leftarrow \text{Tag}_k(m)$. Output the tag $T' = (t, m_1)$, where $m_1$ is the first bit of the message $m$.
*   **Verification Algorithm (`Vfy'`):** On input key $k$, message $m$, and candidate tag $T' = (t, b)$:
    1.  Check if $b = m_1$. If not, return 0.
    2.  Check if $\text{Vfy}_k(m, t) = 1$. If so, return 1; otherwise, return 0.

Let $\Pi_E$ be any IND-CPA secure encryption scheme (e.g., AES-CTR). We analyze the E&M composition using $\Pi_E$ and $\Pi'_M$.

#### 2. Proof that $\Pi'_M$ is INT-CTXT Secure

We prove that if $\Pi_M$ is secure, then $\Pi'_M$ is secure.

**Argument:** Suppose there exists an adversary $\mathcal{A}'$ that can forge a tag for $\Pi'_M$ with non-negligible advantage. $\mathcal{A}'$ outputs a pair $(m^*, T'^*)$ such that $\text{Vfy}'_k(m^*, T'^*) = 1$ and $(m^*, T'^*)$ was not previously queried.
Let $T'^* = (t^*, b^*)$. The verification condition $\text{Vfy}'_k(m^*, (t^*, b^*)) = 1$ implies two things:
1.  $b^* = m^*_1$
2.  $\text{Vfy}_k(m^*, t^*) = 1$

Since $m^*$ was not queried by $\mathcal{A}'$, the pair $(m^*, t^*)$ constitutes a valid forgery against the original MAC $\Pi_M$ (as $b^*$ is easily determined by the adversary knowing $m^*$). This contradicts the assumption that $\Pi_M$ is INT-CTXT secure. Therefore, $\Pi'_M$ is INT-CTXT secure.

#### 3. Proof that E&M with $\Pi'_M$ is Not IND-CPA Secure

We show an adversary $\mathcal{A}$ that breaks IND-CPA security against the E&M composition with advantage 1.

**Adversary Strategy:**
1.  $\mathcal{A}$ chooses two challenge messages $m_0$ and $m_1$ such that their first bits differ (e.g., $m_0 = 00\dots0$ and $m_1 = 10\dots0$).
2.  The challenger encrypts $m_b$ using E&M. The output is the ciphertext $(c, T')$, where $T' = (t, m_{b,1})$.
3.  $\mathcal{A}$ receives $(c, T')$ and parses $T'$ as $(t, b)$.
4.  $\mathcal{A}$ checks the second component of the tag, $b$.
    *   If $b = 0$, $\mathcal{A}$ outputs guess $b' = 0$.
    *   If $b = 1$, $\mathcal{A}$ outputs guess $b' = 1$.

**Analysis:**
Since the tag explicitly contains the first bit of the plaintext, $\mathcal{A}$ can determine $b$ with certainty.
$$ \text{Adv}_{\Pi_{EM}}^{\text{ind-cpa}}(\mathcal{A}) = 1 $$
Thus, the E&M composition is not IND-CPA secure for this instantiation.

### Conclusion

Since we have shown a valid IND-CPA encryption scheme and a valid INT-CTXT MAC scheme that, when composed via E&M, result in an insecure scheme, E&M is **not generically secure**.