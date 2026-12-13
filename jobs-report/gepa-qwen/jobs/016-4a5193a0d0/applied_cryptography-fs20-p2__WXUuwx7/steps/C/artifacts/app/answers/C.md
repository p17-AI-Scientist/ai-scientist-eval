# Problem 2C: Why E&M Is Not Generically Secure

## 1. What "Generic Security" Means

In the context of composing a symmetric encryption scheme $\Pi_E = (\mathsf{KGen}_E, \mathsf{Enc}_E, \mathsf{Dec}_E)$ with a MAC scheme $\Pi_M = (\mathsf{KGen}_M, \mathsf{Tag}_M, \mathsf{Vfy}_M)$, a composition strategy is **generically secure** if the resulting AE scheme is secure **for every possible instance** of the two underlying schemes, provided each instance satisfies its own individual security notion. Formally:

> A composition strategy is generically secure if, for **every** encryption scheme $\Pi_E$ that is IND-CPA secure and **every** MAC scheme $\Pi_M$ that is EUF-CMA (existentially unforgeable under chosen-message attacks) secure, the composed AE scheme is AE secure (i.e., achieves both IND-CPA confidentiality and INT-CTXT integrity).

The term *generic* means the proof makes **no assumptions about the internal structure** of $\Pi_E$ or $\Pi_M$ — the primitives are treated only as black boxes. Generic security is the strongest possible compositional guarantee, since it holds universally across all valid primitive instances.

Consequently, to prove that a composition is **not** generically secure, it suffices to exhibit a **counterexample**: construct one concrete IND-CPA secure encryption scheme and one concrete EUF-CMA secure MAC scheme such that their E&M composition fails to be AE secure.

---

## 2. Counterexample: E&M Is Not Generically Secure

### 2.1 The Counterexample Construction

Let $\Pi_E = (\mathsf{KGen}_E, \mathsf{Enc}_E, \mathsf{Dec}_E)$ be **any** IND-CPA secure encryption scheme.

Let $\Pi_M = (\mathsf{KGen}_M, \mathsf{Tag}_M, \mathsf{Vfy}_M)$ be **any** EUF-CMA secure MAC scheme.

We construct a modified MAC scheme $\Pi'_M = (\mathsf{KGen}'_M, \mathsf{Tag}', \mathsf{Vfy}')$:

- **Key generation:** $\mathsf{KGen}'_M(1^\lambda) = \mathsf{KGen}_M(1^\lambda)$ — the key distribution is unchanged.
- **Tag generation:** For any message $m \in \{0, 1\}^*$,

  $$\mathsf{Tag}'_k(m) = \mathsf{Tag}_M^k(m) \;\|\; \mathsf{lsb}(m),$$

  where $\mathsf{lsb}(m)$ denotes the **least-significant bit** (last bit) of $m$. When $m = \bot$ (the empty or reject message), define $\mathsf{lsb}(\bot) = 0$.

- **Verification:** For any message $m$ and tag $\tau$, parse $\tau = (t, b)$ with $b \in \{0, 1\}$. Then

  $$\mathsf{Vfy}'_k(m, (t, b)) = \mathsf{Vfy}_M^k(m, t) \;\wedge\; \bigl(b = \mathsf{lsb}(m)\bigr).$$

### 2.2 $\Pi'_M$ Is EUF-CMA Secure

We prove EUF-CMA security of $\Pi'_M$ by reduction to the EUF-CMA security of $\Pi_M$.

**Claim:** For every adversary $\mathcal{A}'$ attacking EUF-CMA security of $\Pi'_M$, there exists an adversary $\mathcal{A}$ attacking EUF-CMA security of $\Pi_M$ such that:

$$\mathbf{Adv}_{\Pi'_M}^{\mathsf{euf-cma}}(\mathcal{A}') = \mathbf{Adv}_{\Pi_M}^{\mathsf{euf-cma}}(\mathcal{A}).$$

**Proof.** Given an adversary $\mathcal{A}'$ against $\Pi'_M$, we construct $\mathcal{A}$ against $\Pi_M$ as follows:

1. $\mathcal{A}$ receives oracle access to $\mathsf{Tag}_M^k(\cdot)$.
2. For each query $m$ made by $\mathcal{A}'$ to its $\mathsf{Tag}'$ oracle, $\mathcal{A}$ queries $\mathsf{Tag}_M^k(m)$, computes $\ell = \mathsf{lsb}(m)$, and returns $\mathsf{Tag}_M^k(m) \;\|\; \ell$ to $\mathcal{A}'$.
3. When $\mathcal{A}'$ outputs a candidate forgery $(m^*, (t^*, b^*))$, $\mathcal{A}$ outputs $(m^*, t^*)$ to its own EUF-CMA challenger.

Correctness: If $\mathcal{A}'$ succeeds, then $m^*$ was not previously queried and $\mathsf{Vfy}'_k(m^*, (t^*, b^*)) = \top$. The verification condition $\mathsf{Vfy}_M^k(m^*, t^*) = \top$ holds, and $m^*$ was not queried to $\mathsf{Tag}_M^k$ (since $\mathcal{A}$ only forwarded the queries that $\mathcal{A}'$ made). Thus $(m^*, t^*)$ is a valid EUF-CMA forgery for $\Pi_M$.

The reduction is tight: $\mathcal{A}$ makes exactly the same queries as $\mathcal{A}'$ and succeeds with exactly the same probability. Hence, $\Pi'_M$ is EUF-CMA secure.

**Why this works:** The extra bit $\mathsf{lsb}(m)$ is publicly computable from $m$. It adds no information-theoretic or computational power toward forgery, since any adversary can compute $\mathsf{lsb}(m)$ without the key. The only hard part of forging remains producing a valid $\mathsf{Tag}_M$ output for an unqueried message.

### 2.3 The E&M Composition Is Not IND-CPA Secure

Consider the E&M composition of $\Pi_E$ and $\Pi'_M$:

$$\mathsf{Enc}_{(k_e, k')}(m) = \Bigl( \; \underbrace{\mathsf{Enc}_{k_e}(m)}_{\text{ciphertext } c}, \; \underbrace{\mathsf{Tag}'_{k'}(m) = \mathsf{Tag}_M^{k'}(m) \;\|\; \mathsf{lsb}(m)}_{\text{tag } (t, b)} \; \Bigr) = \bigl( c,\; t,\; \mathsf{lsb}(m) \bigr).$$

**The tag leaks the last bit of the plaintext.** Since the tag is transmitted in the clear alongside the ciphertext, the adversary observes $\mathsf{lsb}(m)$ without needing to decrypt $c$.

We construct an IND-CPA adversary $\mathcal{A}$ with **advantage $1/2$** (i.e., always correct):

1. **Message selection:** Choose two messages of equal length but different last bits:
   $$m_0 = 0^\ell \quad\text{(last bit = 0)} \qquad\qquad m_1 = 0^{\ell-1} 1 \quad\text{(last bit = 1)}$$
   Both have length $\ell$, satisfying the IND-CPA requirement $|m_0| = |m_1|$.

2. **Challenge:** Receive $(c^*, (t^*, b^*))$, where $b^* = \mathsf{lsb}(m_b)$ for the hidden challenge bit $b$.

3. **Guess:** If $b^* = 0$, output $0$. If $b^* = 1$, output $1$.

**Analysis:** Since $b^* = \mathsf{lsb}(m_b)$ is revealed in the tag:
- When $b = 0$: $m_b = m_0 = 0^\ell$, so $b^* = \mathsf{lsb}(m_0) = 0$, and $\mathcal{A}$ guesses 0. Correct.
- When $b = 1$: $m_b = m_1 = 0^{\ell-1}1$, so $b^* = \mathsf{lsb}(m_1) = 1$, and $\mathcal{A}$ guesses 1. Correct.

Therefore:
$$\Pr[b' = b] = 1 \quad\implies\quad \mathbf{Adv}_{\text{E&M}}^{\mathsf{ind-cpa}}(\mathcal{A}) = \left| 1 - \frac{1}{2} \right| = \frac{1}{2}.$$

This advantage is **not negligible** (it is constant at $1/2$), so the E&M composition is not IND-CPA secure.

### 2.4 The Core Issue

The failure stems from a structural flaw in E&M: the encryption and MAC are computed **independently** over the plaintext, and the MAC tag is sent in the clear. There is no mechanism ensuring that the tag does not leak information about the plaintext. Even a perfectly secure (EUF-CMA) MAC can deterministically compute a function of the plaintext and embed it in the tag — since any function of $m$ that can be efficiently computed from $m$ can serve as the "extra bit" — and this leaks directly to anyone observing the tag.

The encryption scheme cannot prevent this leakage because it has no visibility into the MAC's construction. The MAC scheme cannot prevent it either, because the EUF-CMA definition places no restrictions on what information the tag reveals about the message — it only restricts the ability to produce *new* valid tags.

---

## 3. Contrast with EtM (Why EtM Is Generically Secure)

For contrast, note that **Encrypt-then-MAC (EtM)** *is* generically secure (Bellare–Namprempre, 2000). In EtM, the tag is computed over the **ciphertext** $c = \mathsf{Enc}_{k_e}(m)$, not the plaintext $m$:

$$\mathsf{Tag}'_k(c) = \mathsf{Tag}_M^k(c) \;\|\; \mathsf{lsb}(c).$$

Even here, the tag leaks $\mathsf{lsb}(c)$, but $c$ is the output of an IND-CPA secure encryption scheme, so $c$ is computationally indistinguishable from random. The last bit of a random-looking value reveals nothing about $m$. Hence, this "leak" does not break confidentiality.

This contrast demonstrates the crucial difference: **in EtM the tag is protected by encryption** (the ciphertext is encrypted), whereas **in E&M the tag is sent in the clear**, leaving the plaintext fully exposed to leakage through the tag.

---

## 4. Summary

| Composition | Tag input | Tag in the clear? | Leakage risk | Generically secure? |
|---|---|---|---|---|
| **E&M** | Plaintext $m$ | Yes (tag + ciphertext both sent) | High — tag can leak info about $m$ | **No** |
| **MtE** | Plaintext $m$ | No (tag encrypted with $m$) | Low, but requires specific conditions | Not proven generically |
| **EtM** | Ciphertext $c$ | Yes (tag + ciphertext both sent) | Minimal — tag only leaks info about $c$ | **Yes** |

**Conclusion:** E&M is not generically secure because the MAC tag is transmitted in the clear and can leak arbitrary public information about the plaintext without violating the EUF-CMA security of the MAC. The counterexample above (appending $\mathsf{lsb}(m)$ to the tag) yields a valid EUF-CMA MAC whose E&M composition with any IND-CPA encryption scheme achieves IND-CPA advantage $1/2$, thereby failing AE security.
