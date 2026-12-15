# Problem 2F: Using a Key Derivation Function to Fix the Shared-Key Problem

## 1. The Problem

In Problem 2E, the EtM construction failed because CBC-encryption and CBC-MAC used the **same key** $k$. This allowed algebraic cross-layer attacks: the tag $\tau = P_k(C \oplus P_k(IV))$ leaked information about the plaintext because $C = P_k(m \oplus IV)$, and substituting one into the other produced cancellations that exposed $m$.

The Bellare–Namprempre theorem (Problem 2D) guarantees EtM's generic security **only when the encryption and MAC components use independent keys**. The core issue is that key reuse creates algebraic dependencies between the two layers.

## 2. The Fix: Key Derivation

Instead of deriving both algorithms from a single master key $k$, we use a **Key Derivation Function (KDF)** to generate independent, pseudorandom subkeys from $k$.

Let $\mathsf{KDF} : \{0, 1\}^* \times \{0, 1\}^* \to \{0, 1\}^{2\ell}$ be a domain-separated key derivation function (e.g., HKDF, or a simple construction using a PRF). Given a master key $k$ and a context/label string, $\mathsf{KDF}$ outputs a pseudorandom key stream.

**Derive independent keys:**

$$k_E = \mathsf{KDF}(k, \text{"encryption"}), \qquad k_M = \mathsf{KDF}(k, \text{"mac"}).$$

The derivation uses **domain separation** — different context labels ("encryption" vs. "mac") ensure that $k_E$ and $k_M$ are pseudorandomly independent even though they derive from the same master key $k$.

**Use the derived keys in EtM:**

- $\mathsf{Enc}_{k_E, k_M}(n, m)$: Compute $C = \mathsf{Enc}_{k_E}(n, m)$ (CBC-encryption with key $k_E$). Compute $\tau = \mathsf{Tag}_{k_M}(n, C)$ (CBC-MAC with key $k_M$). Output $(n, C, \tau)$.
- $\mathsf{Dec}_{k_E, k_M}(n, C, \tau)$: Verify $\tau = \mathsf{Tag}_{k_M}(n, C)$ using $k_M$. If valid, decrypt $m = \mathsf{Dec}_{k_E}(n, C)$ using $k_E$.

## 3. Why This Works

With independent keys $k_E$ and $k_M$, the algebraic cross-layer attacks from Problem 2E are broken:

- The tag is now $\tau = P_{k_M}(C \oplus P_{k_M}(n))$, which depends on key $k_M$, not $k_E$.
- The ciphertext is $C = P_{k_E}(m \oplus n)$, which depends on key $k_E$.

There is **no algebraic relationship** between $P_{k_E}$ and $P_{k_M}$ because $k_E \neq k_M$ and, crucially, the keys are pseudorandomly independent. The constant-tag attack fails because:

1. Encrypting $m = 0^\ell$ with key $k_E$ gives $C = P_{k_E}(n)$, which reveals no information about $k_M$.
2. The tag $\tau = P_{k_M}(C \oplus P_{k_M}(n))$ cannot be predicted or reused under a different ciphertext because $C$ now depends on $k_E$ while the tag depends on $k_M$ — the two are independent.

The IND-CPA attack also fails: the tag $\tau$ is computed under $k_M$ and encrypts the ciphertext $C$ under $k_E$. Since $k_E$ and $k_M$ are pseudorandomly independent, the tag reveals no information about the plaintext $m$.

## 4. Security Guarantee

By the KDF security (the derived keys $k_E, k_M$ are computationally indistinguishable from independent random keys), and by the Bellare–Namprempre theorem (Problem 2D), the EtM construction with domain-separated derived keys is **generically AE-secure**:

$$\mathsf{Adv}^{\text{ae}}_{\Pi_{EtM}}(\mathcal{A}) \;\le\; \mathsf{Adv}^{\text{kd}}_{\mathsf{KDF}}(\mathcal{B}_1) \;+\; \mathsf{Adv}^{\text{ind-cpa}}_{\Pi_E}(\mathcal{B}_2) \;+\; \mathsf{Adv}^{\text{suf-cma}}_{\Pi_M}(\mathcal{B}_3),$$

where each term is negligible under the respective security assumption.

## 5. Domain Separation in Practice

The domain separation can be implemented simply as:

$$k_E = \mathsf{H}(1 \,\|\, k), \qquad k_M = \mathsf{H}(2 \,\|\, k),$$

where $\mathsf{H}$ is a cryptographic hash function (e.g., SHA-256), or more formally using HKDF with context-specific info strings. The prefix bytes (1, 2) prevent key collision between the two roles.

---

*End of Answer.*
