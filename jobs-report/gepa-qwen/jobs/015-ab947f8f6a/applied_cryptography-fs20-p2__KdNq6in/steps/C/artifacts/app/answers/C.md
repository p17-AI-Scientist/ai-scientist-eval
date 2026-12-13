# Problem 2: Authenticated Encryption (AE) and Generic Composition

## Question C: Why E&M is Not Generically Secure

---

### 1. What "Generic Security" Means

A composition scheme for building an authenticated encryption (AE) scheme from a symmetric encryption scheme $\Pi_E = (\text{KGen}_E, \text{Enc}_E, \text{Dec}_E)$ and a MAC scheme $\Pi_M = (\text{KGen}_M, \text{Tag}, \text{Vfy})$ is said to be **generically secure** if its security can be proven using *only* the assumed security of its component primitives — without exploiting any specific structural properties of either primitive beyond their formal security guarantees.

More precisely:

> **Definition (Generic Security).** A composition scheme $\mathcal{C}(\Pi_E, \Pi_M)$ is generically secure if, for **every** encryption scheme $\Pi_E$ that satisfies IND-CPA security and **every** MAC scheme $\Pi_M$ that satisfies strong unforgeability under chosen-message attack (SUF-CMA) security, the composite scheme $\mathcal{C}(\Pi_E, \Pi_M)$ is AE-secure (i.e., satisfies both IND-CPA and INT-CTXT).

The key phrase is "**for every**" (or "for all"). A generic security proof treats both $\Pi_E$ and $\Pi_M$ as **black-box primitives** and proves that no adversary can break the AE security of the composition, regardless of how the primitives are instantiated, as long as they meet their assumed security notions.

In contrast, if there exists **some** IND-CPA secure $\Pi_E$ and **some** SUF-CMA secure $\Pi_M$ for which the composition is insecure, then the composition is **not generically secure**. The proof cannot be generic because it would have to cover that particular (counter) instantiation.

---

### 2. Demonstration: E&M Fails Generic Security

To show that E&M is not generically secure, it suffices to construct a specific counterexample: an IND-CPA secure encryption scheme $\Pi_E$ and a SUF-CMA secure MAC scheme $\Pi_M$ such that the E&M composition using these two is **not** AE-secure (specifically, not IND-CPA secure).

#### 2.1 The Counterexample Construction

Let $\Pi_E = (\text{KGen}_E, \text{Enc}_E, \text{Dec}_E)$ be **any** IND-CPA secure encryption scheme (for example, AES-CTR, ChaCha20-Poly1305 in encryption-only mode, or AES-CBC with a random IV).

Let $\Pi_M = (\text{KGen}_M, \text{Tag}, \text{Vfy})$ be **any deterministic** MAC scheme that is SUF-CMA secure. Concrete examples include:
- HMAC-SHA256, HMAC-SHA384
- CMAC (AES-CMAC)
- Any PRF-based MAC used deterministically

A deterministic MAC satisfies $\text{Tag}_{k_M}(m)$ always producing the identical tag for the same input $(k_M, m)$. Such schemes are widely used and provably SUF-CMA secure when the underlying function is a secure PRF.

Now consider the E&M composition of these two schemes:

$$
\begin{aligned}
\text{E.M.Enc}_{(k_E, k_M)}(m) &= \big(\, \text{Enc}_{k_E}(m)\,,\; \text{Tag}_{k_M}(m)\, \big) \\
\text{E.M.Dec}_{(k_E, k_M)}(c, t) &= \begin{cases}
\text{Dec}_{k_E}(c) & \text{if } \text{Vfy}_{k_M}(c, t) = \text{accept} \\
\bot & \text{otherwise}
\end{cases}
\end{aligned}
$$

#### 2.2 The Adversary

We construct an adversary $\mathcal{A}$ that breaks the IND-CPA security of the E&M composition with overwhelming advantage.

**Step 1 — Tag extraction query:**  
$\mathcal{A}$ chooses an arbitrary message $m_1 \in \mathcal{M}$ and queries the left-or-right oracle:

$$
\text{LoR}(m_1, m_1) \;\xrightarrow{\mathcal{A}}\; (c_1, t_1)
$$

Since both inputs are identical ($m_1 = m_1$), the oracle always returns the same ciphertext-tag pair regardless of the secret bit $b$:

$$
c_1 = \text{Enc}_{k_E}(m_1) \quad\text{and}\quad t_1 = \text{Tag}_{k_M}(m_1)
$$

The adversary now holds a valid tag for $m_1$.

**Step 2 — Challenge query:**  
$\mathcal{A}$ chooses two distinct messages $m_0, m_1 \in \mathcal{M}$ with $|m_0| = |m_1|$ and $m_0 \neq m_1$, and queries:

$$
\text{LoR}(m_0, m_1) \;\xrightarrow{\mathcal{A}}\; (c^*, t^*)
$$

where:
- if $b = 0$: $c^* = \text{Enc}_{k_E}(m_0)$ and $t^* = \text{Tag}_{k_M}(m_0)$
- if $b = 1$: $c^* = \text{Enc}_{k_E}(m_1)$ and $t^* = \text{Tag}_{k_M}(m_1)$

**Step 3 — Distinguishing:**  
$\mathcal{A}$ compares $t^*$ with $t_1$:

$$
b' = \begin{cases}
1 & \text{if } t^* = t_1 \\
0 & \text{if } t^* \neq t_1
\end{cases}
$$

#### 2.3 Advantage Analysis

Because $\Pi_M$ is deterministic:

- **If $b = 1$:** then $t^* = \text{Tag}_{k_M}(m_1) = t_1$, so $\mathcal{A}$ outputs $b' = 1 = b$. $\mathcal{A}$ is correct.
- **If $b = 0$:** then $t^* = \text{Tag}_{k_M}(m_0)$. Since $\Pi_M$ is a deterministic SUF-CMA MAC, its tag function is a pseudorandom function (PRF). For distinct messages $m_0 \neq m_1$, a secure PRF produces distinct outputs with overwhelming probability. Formally:

$$
\Pr\big[\, \text{Tag}_{k_M}(m_0) = \text{Tag}_{k_M}(m_1) \,\big] \;\leq\; \text{negl}(\lambda)
$$

Thus, with overwhelming probability, $t^* \neq t_1$, and $\mathcal{A}$ outputs $b' = 0 = b$. $\mathcal{A}$ is correct.

The advantage is therefore:

$$
\begin{aligned}
\text{Adv}^{\text{ind-cpa}}_{\text{E.M}}(\mathcal{A}) 
&= \Big|\, \Pr[b' = b] - \tfrac{1}{2} \,\Big| \\
&= \Big|\, (1 - \text{negl}(\lambda)) - \tfrac{1}{2} \,\Big| \\
&= \tfrac{1}{2} - \text{negl}(\lambda)
\end{aligned}
$$

This advantage is **non-negligible** (indeed, it is $1/2$, the maximum possible for a bit-bisecting game). Therefore, $\mathcal{A}$ efficiently breaks the IND-CPA security of the E&M composition.

#### 2.4 Why the Counterexample Is Valid

The counterexample is valid because:

1. $\Pi_E$ is IND-CPA secure (this was assumed from the start; the attack does not target the encryption at all — it targets the tag).
2. $\Pi_M$ is SUF-CMA secure (any deterministic PRF-based MAC like HMAC is SUF-CMA; the fact that it is deterministic does not contradict its SUF-CMA security — determinism is a property of the algorithm, while SUF-CMA captures forgery resistance).
3. The adversary $\mathcal{A}$ runs in negligible additional time (two oracle queries and one comparison) and uses negligible memory.

Since the E&M composition is insecure for this specific pair of valid component primitives, **no generic proof of AE-security can exist for E&M**. The proof would need to hold for this instantiation, but it demonstrably fails.

---

### 3. Why This Attacks the E&M Design Specifically

The root cause of the insecurity is that E&M computes the MAC tag on the **plaintext** and includes the tag in the output:

$$
\text{E.M.Enc}(m) = (\,\text{Enc}_E(m),\; \text{Tag}_M(m)\,)
$$

Because the tag is deterministic and tied to the plaintext, it acts as a **plaintext fingerprint** embedded in the ciphertext. The adversary does not even need to break the encryption; it can distinguish by comparing tags. This is the fundamental design flaw of E&M that prevents generic security.

In contrast, EtM (Encrypt-then-MAC) computes the tag on the **ciphertext**:

$$
\text{EtM.Enc}(m) = (\,\text{Enc}_E(m),\; \text{Tag}_M(\text{Enc}_E(m))\,)
$$

The tag now binds to the ciphertext, not the plaintext. Since the ciphertext hides the plaintext (by IND-CPA of $\Pi_E$), the tag reveals no information about the message. This is why EtM is generically secure.

---

### Summary

- **Generic security** means: the composition is secure for *all* IND-CPA encryption schemes and *all* SUF-CMA MAC schemes.
- **E&M is not generically secure** because there exist valid component instantiations (e.g., any IND-CPA encryption + any deterministic SUF-CMA MAC) for which E&M fails IND-CPA: the deterministic MAC tag on the plaintext leaks which message was encrypted, enabling a trivial distinguisher.
