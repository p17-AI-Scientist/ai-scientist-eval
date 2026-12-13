# Problem 2C: Why Encrypt-and-MAC Is Not Generically Secure

## What "Generic Security" Means

In the context of composing encryption and MAC schemes to build an authenticated encryption (AE) scheme, **generic security** means the following:

A composition $\text{Comp}(\Pi_E, \Pi_M)$ is **generically secure** if, assuming only the standard security of the underlying primitives — namely, that $\Pi_E$ is IND-CPA secure and $\Pi_M$ is existentially unforgeable under chosen-message attacks (EUF-CMA) or strongly unforgeable under chosen-message attacks (SUF-CMA) — the composition itself achieves AE security (i.e., both IND-CPA and INT-CTXT).

Formally, a composition is generically secure if there exists a **tight, modular reduction** that, given any adversary $\mathcal{A}$ against the AE security of the composition, constructs adversaries $\mathcal{A}_E$ and $\mathcal{A}_M$ such that:

$$\text{Adv}_{\text{Comp}(\Pi_E, \Pi_M)}^{\text{ae}}(\mathcal{A}) \leq \text{Adv}_{\Pi_E}^{\text{ind-cpa}}(\mathcal{A}_E) + \text{Adv}_{\Pi_M}^{\text{euf-cma/suf-cma}}(\mathcal{A}_M)$$

where the advantages of $\mathcal{A}_E$ and $\mathcal{A}_M$ are bounded by polynomial-time simulations that use $\mathcal{A}$ as a subroutine, and where **no additional assumptions** are made about the internal structure of $\Pi_E$ or $\Pi_M$ beyond their assumed IND-CPA and EUF-CMA/SUF-CMA security, respectively.

In other words, the security proof should work for **any** pair of IND-CPA encryption and EUF-CMA MAC — the proof should be "generic" in that it treats the primitives as black boxes. If no such reduction exists, or if the composition requires extra assumptions (e.g., that the MAC tag reveals no information about the plaintext, or that the encryption resists ciphertext malleability), then the composition is **not generically secure**.

Bellare and Namprempre (2000) proved that among the three standard compositions, **only Encrypt-then-MAC (EtM) is generically secure**. E&M and MtE are not.

---

## Demonstration: E&M Is Not Generically Secure

We show that E&M is not generically secure by constructing a concrete adversary that breaks IND-CPA security of the E&M composition for **any** IND-CPA encryption scheme and any EUF-CMA MAC scheme (assuming the MAC is a valid MAC that outputs distinct tags for distinct messages with overwhelming probability).

### The E&M Construction

Given $\Pi_E = (\text{KGen}_E, \text{Enc}_E, \text{Dec}_E)$ and $\Pi_M = (\text{KGen}_M, \text{Tag}, \text{Vfy})$, the E&M composition $\Pi = \text{E\&M}(\Pi_E, \Pi_M)$ is defined as:

- **Key Generation:** $(k_E, k_M) \xleftarrow{\$} \text{KGen}_E(1^\lambda) \times \text{KGen}_M(1^\lambda)$
- **Encryption** of message $m$: output $(\text{Enc}_E(k_E, m), \text{Tag}(k_M, m))$
- **Decryption** of $(c, t)$: parse to recover $m' = \text{Dec}_E(k_E, c)$, then verify $\text{Vfy}(k_M, m', t)$

### The Attack

We construct an adversary $\mathcal{A}$ that breaks IND-CPA security of $\Pi$ with overwhelming advantage. The attack exploits the fact that the MAC tag is computed over the plaintext and sent in the **clear**, thereby leaking information about the plaintext.

**Adversary $\mathcal{A}$ in the IND-CPA game:**

1. **Choose two distinct, equal-length messages** $m_0 \neq m_1$ of the adversary's choosing.

2. **Receive the challenge ciphertext** $(c^*, t^*)$ from the challenger, where:
   $$c^* = \text{Enc}_E(k_E, m_b), \quad t^* = \text{Tag}(k_M, m_b)$$
   for some unknown bit $b \xleftarrow{\$} \{0, 1\}$.

3. **Query the encryption oracle** on $m_1$, receiving $(c_{\text{query}}, t_{\text{query}})$ where:
   $$t_{\text{query}} = \text{Tag}(k_M, m_1)$$

4. **Compare tags:**
   - If $t^* = t_{\text{query}}$, output $b' = 1$.
   - Otherwise, output $b' = 0$.

### Correctness of the Attack

**Case $b = 1$:** The challenge tag is $t^* = \text{Tag}(k_M, m_1) = t_{\text{query}}$. Therefore, $\mathcal{A}$ outputs $b' = 1$, which is correct.

**Case $b = 0$:** The challenge tag is $t^* = \text{Tag}(k_M, m_0)$. Since $m_0 \neq m_1$ and $\Pi_M$ is a valid MAC scheme, any correct MAC must ensure that for distinct messages, the tags are distinct (this follows from the unforgeability requirement: if $\text{Tag}(k_M, m_0) = \text{Tag}(k_M, m_1)$ with non-negligible probability, an adversary could trivially forge). Thus, $t^* \neq t_{\text{query}}$ with overwhelming probability, so $\mathcal{A}$ outputs $b' = 0$, which is correct.

Therefore:

$$\Pr[\mathcal{A} \text{ wins}] = \Pr[b = 1] \cdot 1 + \Pr[b = 0] \cdot (1 - \epsilon) = \frac{1}{2} + \frac{1}{2}(1 - \epsilon) = 1 - \frac{\epsilon}{2}$$

where $\epsilon$ is the collision probability of the MAC on distinct inputs (negligible for any proper MAC).

### Advantage

The advantage of $\mathcal{A}$ is:

$$\text{Adv}_{\Pi}^{\text{ind-cpa}}(\mathcal{A}) = \left| \Pr[b' = b] - \frac{1}{2} \right| = \left| 1 - \frac{\epsilon}{2} - \frac{1}{2} \right| = \frac{1}{2} - \frac{\epsilon}{2} \approx \frac{1}{2}$$

This advantage is **far from negligible** (it is essentially $1/2$). Thus, E&M is not IND-CPA secure, and therefore not AE-secure.

### Why This Demonstrates Lack of Generic Security

The attack above does **not** depend on any specific structure of $\text{Enc}_E$ or $\text{Tag}$. It works against **any** IND-CPA encryption scheme and any valid MAC scheme, simply because the E&M construction sends the plaintext tag in the clear. This is a structural flaw of the E&M paradigm itself, not a weakness of any particular encryption or MAC instance.

In contrast, a generically secure composition like EtM has no such structural weakness: the tag is computed over the ciphertext (which is already encrypted), so no plaintext information leaks through the tag.

This demonstrates that E&M is **not generically secure** — it fails AE security regardless of which IND-CPA encryption and EUF-CMA MAC are used, because the composition itself leaks plaintext information via the MAC tag.

---

### Summary

| Aspect | Explanation |
|--------|-------------|
| **Generic security** | Security holds under standard assumptions on the underlying primitives alone, via a modular black-box reduction |
| **Why E&M fails** | The MAC tag is computed over the plaintext and sent in clear, leaking information about $m$ |
| **Attack** | Adversary sends $(m_0, m_1)$, gets $(c^*, t^*)$, queries oracle on $m_1$, compares $t^*$ with oracle's tag |
| **Why "generic"** | The attack exploits only the structure of E&M, not any weakness of a specific $\Pi_E$ or $\Pi_M$ |

---

### Reference

- M. Bellare and C. Namprempre, "Authenticated Encryption: Relations among Notions and Analysis of the Generic Composition Paradigm," *Lecture Notes in Computer Science*, vol. 1880, pp. 571–587, Springer, 2000.
