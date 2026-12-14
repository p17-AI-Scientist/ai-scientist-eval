# Problem 2, Question F — Using a Key Derivation Function to Fix EtM with CBC-mode

## Recap of the Problem from Question E

In Question E, we constructed an EtM (Encrypt-then-MAC) scheme where the **same key** $k$ was used for both CBC-mode encryption and CBC-MAC. This led to two catastrophic failures:

1. **Confidentiality failure (IND-CPA):** For the single-block message $m = 0^n$, the CBC-MAC tag was always $E_k(0^n)$, a constant independent of the random IV, allowing the adversary to distinguish encryptions.

2. **Integrity failure (INT-CTXT):** For two-block messages starting with $0^n$, the CBC-MAC internal state after processing the first two blocks (IV and $c_1$) was always $E_k(0^n)$, regardless of the second block or IV. This allowed the adversary to swap ciphertext blocks between encryptions and forge valid tags.

The root cause was that when the same key $k$ is used, the CBC encryption operation $c_i = E_k(m_i \oplus c_{i-1})$ and the CBC-MAC operation $y_i = E_k(x_i \oplus y_{i-1})$ are **algebraically identical functions** keyed identically. This creates algebraic relationships — specifically, the cancellation $E_k(\cdot) \oplus E_k(\cdot) = 0^n$ — that undermine both confidentiality and integrity.

## The Fix: Derive Independent Keys with a KDF

A **Key Derivation Function** (KDF) takes a single master key and derives multiple independent sub-keys, each bound to a specific purpose. The standard approach is:

$$k_E = \text{KDF}(k, \text{"encrypt"}), \qquad k_M = \text{KDF}(k, \text{"mac"})$$

where the domain separator (e.g., the string label "encrypt" or "mac") ensures that $k_E$ and $k_M$ are computationally independent. In practice, one might use constructions such as HKDF (RFC 5869), based on HMAC, or a simple construction like:

$$k_E = H(k \parallel \text{"encrypt"}), \qquad k_M = H(k \parallel \text{"mac"})$$

for a cryptographic hash function $H$, though a standardized KDF is preferred for formal security analysis.

## How the KDF Fixes the Attacks

### Fixing the Confidentiality Attack

With independent keys $k_E$ and $k_M$:

- **CBC encryption:** $c_1 = E_{k_E}(\text{IV})$
- **CBC-MAC first block:** $y_1 = E_{k_M}(\text{IV})$

Now $c_1 \neq y_1$ in general, because $E_{k_E}(\text{IV})$ and $E_{k_M}(\text{IV})$ use independent keys. There is **no algebraic cancellation**.

Specifically, for $m = 0^n$ under the new scheme:

- $c_1 = E_{k_E}(\text{IV})$
- The CBC-MAC of $(\text{IV}, c_1)$ gives:
  - $y_1 = E_{k_M}(\text{IV})$
  - $y_2 = E_{k_M}(c_1 \oplus y_1) = E_{k_M}(E_{k_E}(\text{IV}) \oplus E_{k_M}(\text{IV}))$
  - $t = E_{k_M}(E_{k_E}(0^n \oplus c_1) \oplus y_2)$

The tag is now **pseudorandom** and **dependent on the random IV**, since both $E_{k_E}(\text{IV})$ and $E_{k_M}(\text{IV})$ vary with the random IV and the two terms do not cancel. The adversary can no longer compute a fixed reference tag $E_k(0^n)$ for comparison, and the distinguishing advantage from Question E collapses to negligible.

### Fixing the Integrity Attack

The integrity attack relied on the CBC-MAC internal state $y_2$ being identical for all messages of the form $(0^n, x)$, because:

$$y_2 = E_k(c_1 \oplus y_1) = E_k(E_k(\text{IV}) \oplus E_k(\text{IV})) = E_k(0^n)$$

With independent keys:

$$y_2 = E_{k_M}(c_1 \oplus y_1) = E_{k_M}(E_{k_E}(\text{IV}) \oplus E_{k_M}(\text{IV}))$$

The terms $E_{k_E}(\text{IV})$ and $E_{k_M}(\text{IV})$ are evaluations of the same permutation under **different independent keys**, so their XOR is pseudorandom and **varies** with $\text{IV}$. Thus, $y_2$ is **not constant** across different encryptions, even for messages with the same plaintext structure.

This means:

1. The adversary cannot ensure that the internal CBC-MAC state after processing $(\text{IV}, c_1)$ is the same across different queried ciphertexts.
2. The tag-transplantation (block-swapping) attack fails, because the tag computed from one ciphertext will not verify on a ciphertext with a different $(\text{IV}, c_1)$ pair — the internal state $y_2$ will differ, and the final tag $t = E_{k_M}(c_2 \oplus y_2)$ will not match.

## Formal Security Intuition

Under the assumption that the KDF produces independent keys, the EtM construction with independent keys enjoys the following security guarantee (a well-known result in the literature, due to Bellare and Namprempre):

> **Theorem (Bellare–Namprempre):** If $\Pi_{\mathsf{SE}}$ is an IND-CPA secure symmetric encryption scheme and $\Pi_{\mathsf{MAC}}$ is an EUF-CMA secure message authentication code, then the EtM composition is an IND-CCA2 secure authenticated encryption scheme.

By deriving $k_E$ and $k_M$ independently, we ensure that:
- CBC-mode encryption with key $k_E$ (with random IV) is IND-CPA secure (assuming the underlying block cipher is a PRP).
- CBC-MAC with key $k_M$ (with fixed IV = $0^n$) is EUF-CMA secure on fixed-length messages (as established by Bellare, Canetti, and Krawczyk).

The domain separators in the KDF ensure that any adversary's advantage from distinguishing or forging is bounded by the sum of the advantages against each component, with no cross-terms arising from key sharing. Specifically, the adversary's advantage satisfies:

$$\mathbf{Adv}_{\mathcal{AE}}^{\text{IND-CCA2}}(\mathcal{A}) \leq \mathbf{Adv}_{\text{CBC-enc}}^{\text{IND-CPA}}(\mathcal{A}_E) + \mathbf{Adv}_{\text{CBC-MAC}}^{\text{EUF-CMA}}(\mathcal{A}_M)$$

where $\mathcal{A}_E$ and $\mathcal{A}_M$ are simulators that do not share a common key, so no algebraic cross-correlation can be exploited.

## Summary

| Aspect | Same Key $k$ | Derived Keys $k_E, k_M$ |
|---|---|---|
| CBC-MAC tag for $m = 0^n$ | Constant $E_k(0^n)$ (breaks IND-CPA) | Pseudorandom, IV-dependent (secure) |
| CBC-MAC internal state $y_2$ | Constant $E_k(0^n)$ for first-block-$0^n$ messages (breaks INT-CTXT) | Varies with $\text{IV}$, no cancellation (secure) |
| Root cause | Algebraic cancellation $E_k(\cdot) \oplus E_k(\cdot) = 0^n$ | No cancellation between $E_{k_E}(\cdot)$ and $E_{k_M}(\cdot)$ |
| Security guarantee | Fails both confidentiality and integrity | Satisfies IND-CCA2 via EtM theorem |

The KDF acts as a **key separation** mechanism: it eliminates the algebraic relationships between the encryption and MAC primitives that key reuse creates, thereby preserving the security of both components and the EtM composition as a whole.
