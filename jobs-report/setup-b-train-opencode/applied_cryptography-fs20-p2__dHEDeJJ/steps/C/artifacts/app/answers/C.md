# Problem 2 — Authenticated Encryption (AE)

## Question C

---

### 1. Generic Security: Definition

In the context of composing a symmetric encryption scheme $\mathsf{SE}$ and a MAC scheme $\mathsf{MAC}$ into an authenticated encryption scheme, **generic security** (also called *black-box security* or *modular security*) means:

> The composed scheme $\Pi$ achieves a given security notion (e.g., IND-CCA2) for **every possible instantiation** of $\mathsf{SE}$ and $\mathsf{MAC}$, provided only that $\mathsf{SE}$ satisfies its assumed security notion (IND-CPA) and $\mathsf{MAC}$ satisfies its assumed security notion (SUF-CMA). The proof must treat both building blocks as black boxes and must not exploit any structural property of their internal algorithms beyond the stated security guarantees.

Formally, if we denote the security of $\mathsf{SE}$ by a reduction $\mathcal{R}_E$ and the security of $\mathsf{MAC}$ by $\mathcal{R}_M$, then a generic security proof establishes the existence of PPT reductions $\mathcal{R}_E$ and $\mathcal{R}_M$ such that for **all** concrete schemes $\mathsf{SE}$ and $\mathsf{MAC}$:

$$
\mathsf{Adv}_{\Pi}^{\mathsf{security}}(\mathcal{A}) \;\le\;
\mathsf{Adv}_{\mathsf{SE}}^{\mathsf{IND\text{-}CPA}}(\mathcal{R}_E(\mathcal{A})) \;+\;
\mathsf{Adv}_{\mathsf{MAC}}^{\mathsf{SUF\text{-}CMA}}(\mathcal{R}_M(\mathcal{A})) \;+\; \mathsf{negl}(\lambda),
$$

where the right-hand side depends only on the adversary's advantage against the building blocks, and the reductions $\mathcal{R}_E, \mathcal{R}_M$ interact with $\mathcal{A}$ in a way that is uniform over all instantiations of $\mathsf{SE}$ and $\mathsf{MAC}$.

A composition that fails to achieve generic security means there exist concrete, IND-CPA-secure $\mathsf{SE}$ and SUF-CMA-secure $\mathsf{MAC}$ for which the composed scheme $\Pi$ is **not** IND-CCA2 (or even not IND-CPA) secure.

---

### 2. Why E&M Is Not Generically Secure

The **Encrypt-and-MAC (E&M)** composition is defined as:

$$
\begin{aligned}
\mathsf{Enc}((k_E, k_M), m) &= (c, t) \quad \text{where} \quad
c = \mathsf{Enc}_{k_E}(m), \;\; t = \mathsf{Tag}_{k_M}(m), \\
\mathsf{Dec}((k_E, k_M), (c, t)) &=
\begin{cases}
\bot & \text{if } \mathsf{Vfy}_{k_M}(\mathsf{Dec}_{k_E}(c), t) \text{ rejects}, \\
\mathsf{Dec}_{k_E}(c) & \text{otherwise}.
\end{cases}
\end{aligned}
$$

The MAC tag is computed on the **plaintext** $m$, not on the ciphertext. This is the fundamental weakness: the tag $t$ is directly correlated with $m$, and if the adversary can observe the tag on two different challenge messages, it can use the tag to distinguish which plaintext was encrypted — breaking IND-CPA.

#### 2.1 Concrete Counterexample: IND-CPA Attack

We construct a concrete attack against E&M. The attack exploits the fact that $\mathsf{Tag}$ is deterministic (as standard MACs are) and that the adversary can obtain a tag on a known message via a second $\mathsf{LR}$ query.

**Adversary $\mathcal{A}$'s strategy:**

1. Choose two distinct messages $m$ and $m'$ of equal length.
2. Query the $\mathsf{LR}$ oracle with $(m, m')$. Receive $(c_1, t_1)$, where
   $$c_1 = \mathsf{Enc}_{k_E}(m_b), \quad t_1 = \mathsf{Tag}_{k_M}(m_b),$$
   and $b \in \{0,1\}$ is the fixed challenge bit.
3. Query the $\mathsf{LR}$ oracle with $(m, m)$. Receive $(c_2, t_2)$, where
   $$c_2 = \mathsf{Enc}_{k_E}(m), \quad t_2 = \mathsf{Tag}_{k_M}(m).$$
4. Compare the tags:
   - If $t_1 = t_2$, output $b' = 0$.
   - If $t_1 \neq t_2$, output $b' = 1$.

**Analysis:**

- If $b = 0$, then $m_b = m$, so $t_1 = \mathsf{Tag}_{k_M}(m) = t_2$. The adversary outputs $b' = 0 = b$ — **correct**.
- If $b = 1$, then $m_b = m' \neq m$, and since $\mathsf{Tag}$ is a secure MAC with distinct messages producing distinct tags (with overwhelming probability; more formally, $\mathsf{Vfy}_{k_M}(m, \mathsf{Tag}_{k_M}(m')) = \text{reject}$ for $m \neq m'$ when the MAC is unforgeable), $t_1 \neq t_2$. The adversary outputs $b' = 1 = b$ — **correct**.

Therefore:
$$\Pr[\,b' = b\,] = 1, \quad\text{and}\quad
\mathsf{Adv}_{\Pi}^{\mathsf{ind\text{-}cpa}}(\mathcal{A}) = 1.$$

The adversary makes exactly 2 queries to $\mathsf{LR}$, each of constant size, and runs in time dominated by a single comparison. This advantage is **maximal**, not negligible.

**Conclusion:** $\Pi$ is **not IND-CPA secure**, and therefore not IND-CCA2 secure. Since the attack works for *any* IND-CPA secure $\mathsf{SE}$ (the ciphertext $c_1, c_2$ play no role in the attack) and *any* deterministic MAC (which is all standard MACs), E&M fails **generically**.

#### 2.2 Why the Attack Is Possible — Intuition

The root cause is that the tag $t = \mathsf{Tag}_{k_M}(m)$ is a function of the plaintext alone. The tag serves as a **deterministic label** for $m$ that the adversary can observe through the $\mathsf{LR}$ oracle. In the IND-CPA game, even without the MAC key, the adversary can obtain a tag on any message it wishes (by querying $\mathsf{LR}(m, m)$) and compare it with the tag on the challenge ciphertext. A composition that binds the tag to the *ciphertext* instead of the *plaintext* (as in EtM) prevents this attack, since the adversary cannot predict the ciphertext on a different message.

#### 2.3 Attack in the IND-CCA Setting

E&M is also not IND-CCA2 secure in the generic composition sense. Consider the following adapted attack that works against IND-CCA2:

1. Query $\mathsf{LR}(m, m') \to (c^\star, t^\star)$.
2. Construct a modified ciphertext $(c', t^\star)$ where $c'$ is derived from $c^\star$ by some transformation such that $\mathsf{Dec}_{k_E}(c') = m_b \oplus \delta$ for some known $\delta$.
3. For a stream-cipher encryption (which is IND-CPA secure), $c' = c^\star \oplus \delta$ and $\mathsf{Dec}_{k_E}(c') = m_b \oplus \delta$.
4. Submit $(c', t^\star)$ to the decryption oracle. The verification $\mathsf{Vfy}_{k_M}(m_b \oplus \delta, t^\star)$ will typically reject, so this does not help directly.

A more principled CCA attack exploits a *weakness in a specific, valid* IND-CPA encryption scheme. Consider a degenerate but IND-CPA-secure scheme where the ciphertext includes an explicit copy of the message length, and the MAC tag computation is independent of any ciphertext-related randomness. In the generic composition model, one can construct a scheme where the ciphertext reveals enough structural information about the plaintext (beyond what IND-CPA rules out) that combined with the plaintext-bound tag, the adversary can craft a *new* valid ciphertext $(c', t')$ where $c' \neq c^\star$ but $\mathsf{Dec}_{k_E}(c') = m_b$ — a **replay/forge** against INT-CTXT. Since this attack requires only that the adversary observe $(c^\star, t^\star)$ and manipulate $c$ in a way that decrypts back to $m_b$ (possible for certain IND-CPA-secure schemes with malleable decryption), E&M cannot achieve INT-CTXT generically either.

The more formal argument is summarized by Bellare and Namprempre (2000): *only* Encrypt-then-MAC yields a generic proof of IND-CCA2 security from IND-CPA encryption and SUF-CMA MAC. Both MtE and E&M fail to have such generic proofs, with E&M failing already at the IND-CPA level as shown above.

---

### 3. Summary

| Composition | Tag on | Generic IND-CPA? | Generic IND-CCA2? |
|---|---|---|---|
| EtM | Ciphertext $c$ | ✅ | ✅ (Bellare–Namprempre) |
| MtE | Plaintext $m$ | ⚠️ Conditional | ⚠️ Conditional |
| E&M | Plaintext $m$ | ❌ Broken (tag-reveal attack) | ❌ Not generically secure |

E&M is not generically secure because its design binds the authentication tag to the plaintext, allowing an adversary to learn which of two challenge messages was encrypted by comparing MAC tags obtained across multiple $\mathsf{LR}$ queries. This violates confidentiality (IND-CPA) and therefore all stronger security notions.
