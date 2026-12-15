# Problem 2, Question C — Generic Security and Why E&M Fails It

## 1. What "Generic Security" Means

In the context of composing encryption and MAC schemes to build an authenticated-encryption (AE) primitive, **generic security** (also called *generic composition security*) means the following:

> A composition strategy (EtM, MtE, or E&M) is *generically secure* if, for **every** IND-CPA secure encryption scheme $\Sigma_E$ and **every** EUF-CMA secure MAC scheme $\Sigma_M$, the resulting composed scheme is AE-secure (i.e., both IND-CPA and INT-CTXT secure), with a security reduction that treats $\Sigma_E$ and $\Sigma_M$ as *black boxes*.

The key aspects of "generic" are:

- **Black-box treatment:** The reduction algorithm may query the encryption and MAC oracles but cannot inspect their internal structure. The proof must work for *any* instantiation of $\Sigma_E$ and $\Sigma_M$ that individually satisfies their respective security notions.

- **Universality:** The statement must hold for *all* valid instantiations, not just for "natural" or "well-behaved" ones. A single counterexample instantiation suffices to show that a composition is *not* generically secure.

- **Quantified security bound:** Formally, if $\mathbf{Adv}^{\mathrm{IND\text{-}CPA}}_{\Sigma_E}(\cdot)$ and $\mathbf{Adv}^{\mathrm{EUF\text{-}CMA}}_{\Sigma_M}(\cdot)$ bound the advantages against the components, a generic security proof yields a bound of the form
  $$\mathbf{Adv}^{\mathrm{IND\text{-}CPA}}_{\mathcal{AE}}(\mathcal{A}) \;\leq\; \sum_i c_i \cdot \mathbf{Adv}^{\mathrm{IND\text{-}CPA}}_{\Sigma_E}(\mathcal{A}_i) \;+\; \sum_j d_j \cdot \mathbf{Adv}^{\mathrm{EUF\text{-}CMA}}_{\Sigma_M}(\mathcal{A}'_j),$$
  where the coefficients $c_i, d_j$ depend only on the structure of the composition, not on the specifics of $\Sigma_E$ or $\Sigma_M$.

This was formalized by Bellare and Namprempre (2000), who proved that **Encrypt-then-MAC (EtM)** is generically secure, while **MAC-then-Encrypt (MtE)** and **Encrypt-and-MAC (E&M)** are *not*.

---

## 2. E&M Does Not Achieve Generic Security

We demonstrate that E&M fails generic security by constructing an explicit counterexample: an IND-CPA secure encryption scheme and an EUF-CMA secure MAC scheme whose E&M composition is **not** IND-CPA secure (and hence not AE-secure).

### 2.1. The Counterexample

#### The Encryption Scheme $\Sigma_E$

Let $\Sigma_E = (\mathsf{KGen}_E, \mathsf{Enc}_E, \mathsf{Dec}_E)$ be *any* IND-CPA secure encryption scheme. For concreteness, suppose $\Sigma_E$ is a standard scheme such as AES-GCM or AES-CBC + PKCS#7 (the specific instantiation does not matter — the proof works for *any* IND-CPA secure scheme).

#### The MAC Scheme $\Sigma_M$

Let $\Sigma_M = (\mathsf{KGen}_M, \mathsf{Tag}_M, \mathsf{Vfy}_M)$ be an arbitrary EUF-CMA secure MAC scheme (e.g., HMAC with a cryptographic hash function). We now construct a **modified** MAC scheme $\Sigma_M'$ as follows:

- **Key generation:** $\mathsf{KGen}_M'(1^\lambda)$ outputs the same key $k$ that $\mathsf{KGen}_M(1^\lambda)$ would output.

- **Tagging:** On input a message $m \in \{0, 1\}^*$:
  $$\mathsf{Tag}_{k}'(m) \;=\; \bigl(\, \mathsf{Tag}_{k}(m) \;\|\; m[0] \,\bigr)$$
  where $\mathsf{Tag}_{k}(m)$ is the tag from the original MAC scheme, and $m[0]$ denotes the **first bit** of the message $m$.

- **Verification:** On input $(m, t')$, where $t' = (u, b)$:
  $$\mathsf{Vfy}_{k}'(m, (u, b)) \;=\; \mathsf{Vfy}_{k}(m, u) \;\wedge\; (m[0] = b).$$

### 2.2. $\Sigma_M'$ is EUF-CMA Secure

We prove EUF-CMA security by reduction to the original MAC $\Sigma_M$.

Suppose there exists an adversary $\mathcal{A}'$ that forges $\Sigma_M'$ with non-negligible advantage. We construct an adversary $\mathcal{A}$ against $\Sigma_M$:

1. $\mathcal{A}$ runs $\mathcal{A}'$ internally.
2. When $\mathcal{A}'$ queries its MAC oracle on message $m$, $\mathcal{A}$ queries the $\Sigma_M$ oracle on $m$, receives tag $t = \mathsf{Tag}_k(m)$, and returns $t' = (t \,\|\, m[0])$ to $\mathcal{A}'$.
3. When $\mathcal{A}'$ outputs a forgery $(m^*, (u^*, b^*))$, $\mathcal{A}$ outputs $(m^*, u^*)$ as its own forgery for $\Sigma_M$.

For $\mathcal{A}'$'s forgery to be valid under $\Sigma_M'$, we must have:
- $\mathsf{Vfy}_{k}'(m^*, (u^*, b^*)) = 1$, i.e., $\mathsf{Vfy}_k(m^*, u^*) = 1$ **and** $m^*[0] = b^*$,
- $m^*$ was not previously queried by $\mathcal{A}'$.

The second condition ensures $m^*$ was not queried by $\mathcal{A}$ to the $\Sigma_M$ oracle either. The first condition implies $(m^*, u^*)$ is a valid $\Sigma_M$ tag. Therefore, $\mathcal{A}$ wins the EUF-CMA game for $\Sigma_M$ whenever $\mathcal{A}'$ wins for $\Sigma_M'$. It follows that:
$$\mathbf{Adv}^{\mathrm{EUF\text{-}CMA}}_{\Sigma_M'}(\mathcal{A}') \;\leq\; \mathbf{Adv}^{\mathrm{EUF\text{-}CMA}}_{\Sigma_M}(\mathcal{A}).$$
Since $\Sigma_M$ is EUF-CMA secure, so is $\Sigma_M'$.

**Intuition:** The additional bit $m[0]$ in the tag does not help the adversary forge because the adversary can always set $b^* = m^*[0]$ on their own — they know $m^*$. What the adversary still needs is a valid $\mathsf{Tag}_k(m^*)$ for a *new* message $m^*$, which requires breaking the underlying MAC's unforgeability.

### 2.3. The E&M Composition is Not IND-CPA Secure

Now consider the E&M composition of $\Sigma_E$ and $\Sigma_M'$:
- Encryption of $m$: $c = \mathsf{Enc}_{k_E}(m)$, $\;\; t = \mathsf{Tag}_{k_M}'(m) = (\mathsf{Tag}_{k_M}(m) \,\|\, m[0])$, output $(c, t)$.
- Decryption of $(c, t)$ where $t = (u, b)$: recover $m' = \mathsf{Dec}_{k_E}(c)$; accept iff $\mathsf{Vfy}_{k_M}(m', u) = 1$ and $m'[0] = b$.

We build an adversary $\mathcal{A}$ against the IND-CPA security of this composed scheme:

1. $\mathcal{A}$ chooses two messages $m_0$ and $m_1$ of equal length such that $m_0[0] \neq m_1[0]$.
   For example, let $m_0 = 0 \,\|\, x$ and $m_1 = 1 \,\|\, x$ for an arbitrary string $x$.
2. $\mathcal{A}$ submits $(m_0, m_1)$ to the IND-CPA challenger.
3. The challenger picks $b \in \{0, 1\}$ uniformly at random and returns $(c^*, t^*)$ where $t^* = (u^*, b^*) = \mathsf{Tag}_{k_M}'(m_b)$.
4. $\mathcal{A}$ outputs $b' = b^*$ (i.e., the last component of $t^*$).
5. $\mathcal{A}$ wins if $b' = b$.

**Analysis:** Since $t^* = (\mathsf{Tag}_{k_M}(m_b), m_b[0])$, the component $b^*$ equals $m_b[0]$ by definition. The adversary outputs $b' = b^* = m_b[0]$.

- If $b = 0$, then $b' = m_0[0] = 0$, so $b' = b$.
- If $b = 1$, then $b' = m_1[0] = 1$, so $b' = b$.

Thus, $\Pr[b' = b] = 1$, and the adversary's advantage is:
$$\mathbf{Adv}^{\mathrm{IND\text{-}CPA}}_{\mathcal{AE}}(\mathcal{A}) \;=\; \Bigl| \Pr[b' = b] - \tfrac{1}{2} \Bigr| \;=\; \Bigl| 1 - \tfrac{1}{2} \Bigr| \;=\; \frac{1}{2}.$$

This advantage is constant (and therefore **non-negligible**), meaning the composed E&M scheme is **not IND-CPA secure**. Since AE-security requires both IND-CPA and INT-CTXT, the scheme is not AE-secure.

### 2.4. Why the Attack Works: The Root Cause

The attack exploits the fact that in E&M, **both** the encryption and the MAC operate on the plaintext, and the MAC tag is transmitted in the clear. Because the tag is public, any information contained in it is immediately available to the adversary. When the MAC leaks even a single bit of the plaintext (as in our modified $\Sigma_M'$), that bit is directly observable in the ciphertext and can be used to break confidentiality.

This demonstrates that E&M cannot provide a generic security guarantee: there exist IND-CPA secure encryptions and EUF-CMA secure MACs whose E&M composition is insecure. A generic proof of E&M's security would need to rule out such constructions, but since the MAC's tag is public by definition, a "generic" reduction cannot assume the tag is information-theoretically hidden from the adversary.

---

## 3. Contrast with EtM

The contrast with Encrypt-then-MAC (EtM) highlights why EtM is generically secure while E&M is not:

| Property | E&M | EtM |
|---|---|---|
| What the MAC covers | Plaintext $m$ | Ciphertext $c$ |
| Can the tag leak plaintext info? | Yes — tag is on $m$, sent in clear | No — tag is on $c$ (ciphertext hides $m$ by IND-CPA) |
| Generic AE-security proof | **Impossible** — counterexample above | **Possible** — Bellare–Namprempre (2000) |

In EtM, the MAC tag authenticates the ciphertext $c$, not the plaintext. Since the ciphertext is IND-CPA secure, the tag (being a function of $c$) does not leak information about $m$. This allows a clean generic reduction. In E&M, the tag is a function of $m$ transmitted openly, so any information in the tag — even a single bit — is available to the adversary and can break IND-CPA.

---

## 4. Summary

- **Generic security** means that the security of the composed scheme follows from the security of its components for *all* valid instantiations, via a black-box reduction.
- **E&M is not generically secure** because we can construct an EUF-CMA secure MAC that leaks one bit of the plaintext in its tag. When this MAC is composed with any IND-CPA encryption via E&M, the leaked bit allows an adversary to break IND-CPA with advantage $1/2$.
- The root cause is that E&M computes the MAC on the plaintext and transmits the tag openly, making the tag a potential channel for plaintext information leakage — something that does not arise in EtM, where the MAC covers the ciphertext instead.
