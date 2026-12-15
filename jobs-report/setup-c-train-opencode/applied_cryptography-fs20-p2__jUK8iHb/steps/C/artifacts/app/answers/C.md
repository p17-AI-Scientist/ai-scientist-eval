# Problem 2, Question C — Why E&M Is Not Generically Secure

## What "Generic Security" Means

In the context of composing a symmetric encryption scheme $\mathcal{E} = (\mathsf{KGen}_E, \mathsf{Enc}, \mathsf{Dec})$ and a MAC scheme $\mathcal{M} = (\mathsf{KGen}_M, \mathsf{Tag}, \mathsf{Vfy})$ into an authenticated-encryption (AE) scheme, **generic security** means the following:

> A composition paradigm $\mathcal{C}(\mathcal{E}, \mathcal{M})$ is **generically secure** if, for **every** encryption scheme $\mathcal{E}$ that is IND-CPA secure and **every** MAC scheme $\mathcal{M}$ that is strongly unforgeable under chosen-message attacks (SUF-CMA), the composed scheme $\mathcal{C}(\mathcal{E}, \mathcal{M})$ is AE-secure (i.e., achieves both IND-CPA confidentiality and INT-CTXT integrity).

In other words, generic security is a **black-box** guarantee: it asserts that any *correctly instantiated* components—used only as oracles and never inspected internally—will yield a secure composed scheme. The components are treated as independent building blocks, and no assumptions are made about the internal structure of $\mathcal{E}$ or $\mathcal{M}$.

The term "generic" refers to the **generic composition paradigm** introduced by Bellare and Namprete (2000), where the encryption and MAC algorithms are accessed only through their public interfaces, and the security of the composed scheme must hold regardless of how the individual schemes are instantiated (as long as they satisfy their respective security definitions).

---

## Why E&M Fails Generic Security

We show that E&M is **not** generically secure by constructing a specific pair of individually-secure schemes $(\mathcal{E}, \mathcal{M})$ such that the E&M composition is **not** AE-secure. This suffices to disprove generic security, because generic security requires the composition to be secure for *all* valid instantiations, not just some.

### The Counterexample

Let $\mathcal{E} = (\mathsf{KGen}_E, \mathsf{Enc}, \mathsf{Dec})$ be **any** IND-CPA secure encryption scheme. For concreteness, we may assume $\mathcal{E}$ is a secure PRF-based encryption (e.g., CTR mode with a random nonce). We keep $\mathcal{E}$ **unmodified**.

Let $\mathcal{M} = (\mathsf{KGen}_M, \mathsf{Tag}, \mathsf{Vfy})$ be **any** SUF-CMA secure MAC scheme (e.g., HMAC or CBC-MAC with a fresh key for each message). We now construct a modified MAC scheme $\mathcal{M}' = (\mathsf{KGen}_{M'}, \mathsf{Tag}', \mathsf{Vfy}')$ as follows:

**Key generation:**
$$\mathsf{KGen}_{M'}(1^\lambda) \text{ runs } \mathsf{KGen}_M(1^\lambda) \text{ and outputs } k_M.$$

**Tag generation:**
$$\mathsf{Tag}'_{k_M}(m) = b \,\|\, \mathsf{Tag}_{k_M}(m),$$
where $b \in \{0, 1\}$ is the **first bit** of the message $m$ (i.e., $b = m[0]$). Here $\|$ denotes concatenation.

**Verification:**
$$\mathsf{Vfy}'_{k_M}(m, \tau) = \begin{cases}
\mathsf{Vfy}_{k_M}(m, \tau') \text{ and } (\tau[0] = m[0]) & \text{if } \tau \text{ has length at least 1}, \\
\text{false} & \text{otherwise},
\end{cases}$$
where $\tau = b \,\|\, \tau'$ for some $b$ and $\tau'$.

### Claim 1: $\mathcal{M}'$ Is SUF-CMA Secure

$\mathcal{M}'$ is also SUF-CMA secure. Intuitively, appending the first bit of the message to the tag is equivalent to adding a small piece of public information that the adversary can compute on their own. More formally, suppose there exists an adversary $\mathcal{A}'$ that breaks the SUF-CMA security of $\mathcal{M}'$. We construct an adversary $\mathcal{A}$ against the SUF-CMA security of $\mathcal{M}$:

- $\mathcal{A}$ receives access to an oracle $\mathsf{Tag}_{k_M}(\cdot)$ for the original MAC $\mathcal{M}$.
- When $\mathcal{A}'$ queries its oracle on message $m$, $\mathcal{A}$ queries $\mathsf{Tag}_{k_M}(m)$ and returns $m[0] \,\|\, \mathsf{Tag}_{k_M}(m)$ to $\mathcal{A}'$.
- When $\mathcal{A}'$ outputs a forgery $(m^*, \tau^*)$ where $\tau^* = b^* \,\|\, \tau^*$ and $m^*$ was not previously queried, $\mathcal{A}$ outputs $(m^*, \tau^*)$ to its own verifier.

Since $\mathcal{A}'$ succeeds with non-negligible probability, $\mathcal{A}$ also succeeds with non-negligible probability, contradicting the SUF-CMA security of $\mathcal{M}$. The only subtlety is that $\mathcal{A}'$ might submit a forgery on a previously queried message $m^* = m_i$ with a different tag; however, since the first bit $m^*[0]$ is fixed and equal to $m_i[0]$, a successful forgery on $\mathcal{M}'$ implies a forgery on $\mathcal{M}$ (i.e., $\tau^* \neq \mathsf{Tag}_{k_M}(m_i)$ but $\mathsf{Vfy}_{k_M}(m_i, \tau^*) = \text{true}$).

Formally, for any adversary $\mathcal{A}'$ against $\mathcal{M}'$:
$$\mathsf{Adv}_{\mathcal{M}', \mathcal{A}'}^{\text{SUF-CMA}}(\lambda) \leq \mathsf{Adv}_{\mathcal{M}, \mathcal{A}}^{\text{SUF-CMA}}(\lambda).$$
Since $\mathcal{M}$ is SUF-CMA secure, $\mathcal{M}'$ is also SUF-CMA secure.

### Claim 2: E&M with $\mathcal{E}$ and $\mathcal{M}'$ Is Not IND-CPA Secure

Now consider the E&M composition of $\mathcal{E}$ and $\mathcal{M}'$:
$$\mathsf{Enc}''_{(k_E, k_M)}(m) = (\mathsf{Enc}_{k_E}(m), \,\, \mathsf{Tag}'_{k_M}(m)) = (\mathsf{Enc}_{k_E}(m), \,\, m[0] \,\|\, \mathsf{Tag}_{k_M}(m)).$$

The ciphertext output includes $m[0]$, the first bit of the plaintext, **unencrypted**. We now construct an adversary $\mathcal{A}$ that breaks the IND-CPA security of this composed scheme:

**IND-CPA attack on E&M($\mathcal{E}$, $\mathcal{M}'$):**

1. $\mathcal{A}$ chooses two messages $m_0$ and $m_1$ such that they are identical in all bits except the first bit. For example:
   $$m_0 = 0^n = 00\ldots0 \quad\text{and}\quad m_1 = 1^n = 11\ldots1.$$
   Clearly, $|m_0| = |m_1| = n$.

2. $\mathcal{A}$ receives the challenge ciphertext:
   $$(c^*, \tau^*) = \mathsf{Enc}''_{(k_E, k_M)}(m_b) = (\mathsf{Enc}_{k_E}(m_b), \,\, m_b[0] \,\|\, \mathsf{Tag}_{k_M}(m_b)).$$

3. $\mathcal{A}$ reads the first bit of $\tau^*$, which is $m_b[0]$.

4. If $\tau^*[0] = 0$, $\mathcal{A}$ outputs $b' = 0$; otherwise, $\mathcal{A}$ outputs $b' = 1$.

5. $\mathcal{A}$ is always correct:
   $$\Pr[b' = b] = 1.$$

Therefore, the IND-CPA advantage of $\mathcal{A}$ is:
$$\mathsf{Adv}_{\mathcal{E} \text{ E\&M } \mathcal{M}' , \mathcal{A}}^{\text{ind-cpa}}(\lambda) = \left| 1 - \frac{1}{2} \right| = \frac{1}{2},$$
which is **non-negligible** (in fact, maximal). This means the composed E&M scheme is trivially broken.

### Conclusion

We have constructed a pair of individually-secure schemes $(\mathcal{E}, \mathcal{M}')$—where $\mathcal{E}$ is any IND-CPA secure encryption and $\mathcal{M}'$ is an SUF-CMA secure MAC—such that their E&M composition fails IND-CPA security. Therefore, E&M is **not generically secure**.

The fundamental problem is that in E&M, the tag is computed directly on the plaintext, which allows a suitably chosen (but still individually-secure) MAC to **leak information** about the plaintext through the tag. This leakage is visible to the adversary **without any decryption oracle access**, and it can break confidentiality even before any attempt at forging a ciphertext. This is a critical distinction from EtM, where the tag is computed on the ciphertext and therefore reveals no information about the plaintext.

---

## Summary

| Concept | Explanation |
|---------|-------------|
| **Generic security** | Security that holds for *all* instantiations of the components as black-box, individually-secure schemes. |
| **E&M fails generic security** | We showed a concrete counterexample: a MAC $\mathcal{M}'$ that is SUF-CMA secure but whose tag reveals the first bit of the message, allowing an adversary to trivially distinguish encryptions of two messages differing only in that first bit. |
| **Why EtM avoids this** | EtM computes the tag over the *ciphertext*, not the plaintext, so the tag reveals no information about the message to an adversary without decryption access. |

---

## References

1. M. Bellare and A. Namprete, "Authenticated Encryption: Relations among Notions and Analysis of the Generic Composition Paradigm," *Lecture Notes in Computer Science*, vol. 1833, pp. 571–587, 2000.
2. M. Bellare, "Introduction to Modern Cryptography," Chapter 8 (Authenticated Encryption), 2006.
3. C. Paar and J. Pelzl, *Understanding Cryptography: A Textbook for Students and Practitioners*, Springer, 2010, Section 10.3.1.
