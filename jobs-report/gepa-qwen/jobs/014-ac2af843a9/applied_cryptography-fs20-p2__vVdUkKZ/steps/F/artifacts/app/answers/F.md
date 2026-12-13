# Problem 2, Question F: Using a Key Derivation Function to Address EtM Key-Reuse Issues

## 1. The Problem (Recap from Question E)

The EtM construction using CBC-encryption and CBC-MAC with a **single shared key** $K$ failed to provide authenticated encryption because:

- **Confidentiality attack:** The CBC-MAC tag for specific messages collapsed to a fixed constant $E_K(0^n)$, revealing which plaintext was encrypted (advantage 1/2).
- **Integrity attack:** The CBC-MAC tag exposed the internal chaining state, enabling a length-extension forgery (advantage 1).

Both attacks exploit the fact that the same key $K$ is used in both the block-cipher-based encryption and the block-cipher-based MAC.

## 2. Key Derivation Function (KDF)

A **Key Derivation Function** (KDF) is a deterministic, pseudorandom function that expands a single key into multiple independent subkeys. Formally, a KDF is a deterministic algorithm:

$$
\textsf{KDF} : \{0,1\}^k \times \{0,1\}^* \to \{0,1\}^{k_1} \times \{0,1\}^{k_2} \times \cdots \times \{0,1\}^{k_m},
$$

where:
- The first input is a **master key** (or key material) $K_{\text{master}} \in \{0,1\}^k$.
- The second input is a **domain-separation label** (or context string) $\mathsf{label} \in \{0,1\}^*$.
- The output is a tuple of **derived subkeys** $(K^{(1)}, K^{(2)}, \ldots, K^{(m)})$.

The essential security property of a KDF is:

> **Pseudorandomness of derived subkeys:** For any two distinct labels $\ell_1 \neq \ell_2$, the derived subkeys $(K^{(1)} = \textsf{KDF}(K_{\text{master}}; \ell_1), K^{(2)} = \textsf{KDF}(K_{\text{master}}; \ell_2), \ldots)$ are computationally indistinguishable from uniformly random, independent keys — even given full knowledge of the labels and the construction of the KDF.

This is the fundamental property that a KDF provides over simply reusing a raw key.

## 3. Solution: Derive Independent Subkeys from a Single Master Key

We replace the shared-key EtM construction with one that derives independent subkeys using domain-separated KDF calls:

### 3.1 Key Derivation

Given a single master key $K_{\text{master}} \in \{0,1\}^k$, compute:

$$
K_E = \textsf{KDF}(K_{\text{master}}; \text{"EtM-encryption"}),
$$

$$
K_M = \textsf{KDF}(K_{\text{master}}; \text{"EtM-MAC"}).
$$

The derivation uses **domain-separated labels** — distinct, non-empty strings that identify the purpose of each derived subkey. This is critical: the two labels must be different to ensure the derived subkeys are independent.

In practice, common KDF constructions include:

- **HKDF** (RFC 5869): Based on HMAC with a PRF, using an extract-then-expand paradigm.
- **AES-CMAC-based KDF**: Iteratively applying CMAC with a counter.
- **Hash-based KDF**: $K^{(i)} = H(K_{\text{master}} \,\|\, i \,\|\, \text{label})$ for a cryptographically secure hash $H$.

For example, using HMAC-SHA-256:

$$
K_E = \text{HMAC-SHA-256}(K_{\text{master}}, \text{"EtM-encryption"}),
$$

$$
K_M = \text{HMAC-SHA-256}(K_{\text{master}}, \text{"EtM-MAC"}).
$$

### 3.2 Revised EtM Construction

The revised construction $\Pi_{\textsf{EtM-KDF}}$ is:

$$
\begin{aligned}
\textsf{Encrypt}(m) &: \quad c = \textsf{CBC-Enc}_{K_E}(m), \quad t = \textsf{CBC-MAC}_{K_M}(c); \quad \text{output } (c, t) \\
\textsf{Decrypt}(c, t) &: \quad \text{if } \textsf{Vfy}_{K_M}(c, t) = 1 \text{ return } \textsf{CBC-Dec}_{K_E}(c); \quad \text{else return } \bot
\end{aligned}
$$

All algorithms from Questions B and D apply verbatim; only the key management differs.

## 4. Why This Resolves Both Attacks

### 4.1 Confidentiality Attack (No Longer Works)

In Question E, the confidentiality attack relied on the adversary being able to compute $E_K(0^n)$ from an encryption oracle query, because the MAC tag used the same key $K$ as the encryption.

With the KDF-based construction:
- The encryption oracle returns $(c, t)$ where $c = \textsf{CBC-Enc}_{K_E}(m)$ and $t = \textsf{CBC-MAC}_{K_M}(c)$.
- For $m = (0^n, 0^n)$, the tag is $T_2 = E_{K_M}(0^n)$, which is an **unknown value** to the adversary.
- In the challenge, the tag for $m_0 = (0^n, 0^n)$ is again $E_{K_M}(0^n)$, and for $m_1 = (0^n, x^n)$ it is $E_{K_M}(E_{K_M}(x^n \oplus c_1) \oplus E_{K_M}(c_1))$.
- The adversary cannot determine whether the tag is $E_{K_M}(0^n)$ or not, because computing $E_{K_M}(0^n)$ requires knowledge of $K_M$.
- By the pseudorandomness property of the KDF, $K_M$ is computationally indistinguishable from a random key. The adversary cannot distinguish $E_{K_M}(0^n)$ from a random $n$-bit string.

**Result:** The advantage against IND-CPA is bounded by the pseudorandomness of the KDF-derived key:

$$
\text{Adv}^{\text{ind-cpa}}_{\Pi_{\textsf{EtM-KDF}}}(\mathcal{A}) \leq \text{Adv}^{\text{prf}}_{\textsf{KDF}}(\mathcal{B}) + \text{negl}(\lambda),
$$

which is negligible for a secure KDF.

### 4.2 Integrity Attack (No Longer Works)

In Question E, the length-extension attack computed $t' = E_{K_M}(y \oplus T_2)$ — a computation that required knowing $K_M$.

With the KDF-based construction:
- The adversary can query the encryption oracle and obtain $(c, t)$, but cannot compute $E_{K_M}(y \oplus T_2)$ without $K_M$.
- By the pseudorandomness property of the KDF, $K_M$ is indistinguishable from a random key, so the adversary has no advantage in computing the extended tag.
- The forgery is prevented by the UF-CMA security of CBC-MAC under key $K_M$.

**Result:** The advantage against INT-CTXT is bounded by the UF-CMA security of CBC-MAC under the derived key:

$$
\text{Adv}^{\text{int-ctxt}}_{\Pi_{\textsf{EtM-KDF}}}(\mathcal{A}) \leq \text{Adv}^{\text{prf}}_{\textsf{KDF}}(\mathcal{B}') + \text{Adv}^{\text{int-ctxt}}_{\textsf{CBC-MAC}, K_M}(\mathcal{B}''),
$$

both of which are negligible.

## 5. Key Security Properties of the KDF-Based Approach

| Property | Explanation |
|---|---|
| **Key independence** | Domain-separated labels ensure $K_E$ and $K_M$ are pseudorandomly independent |
| **Backward secrecy** | Compromising $K_E$ does not reveal $K_M$ (and vice versa), since the KDF is one-way |
| **Scalability** | The same master key can derive any number of independent subkeys for different components |
| **Generic composition** | This brings the shared-key EtM back into the regime of generic security (as proved in Question D), because the derived subkeys behave as if they were independently chosen |

## 6. Concrete Example

Suppose we use HKDF (RFC 5869) with HMAC-SHA-256 as the PRF:

$$
\begin{aligned}
\text{prk} &= \text{HMAC-SHA-256}(K_{\text{master}}, \text{salt}), \\
K_E &= \text{HKDF\_Expand}(\text{prk}, 32, \text{"EtM-encryption"}), \\
K_M &= \text{HKDF\_Expand}(\text{prk}, 32, \text{"EtM-MAC"}).
\end{aligned}
$$

Here the **salt** (an optional random value) provides additional entropy, and the **info** parameter serves as the domain-separation label. The two derived keys $K_E$ and $K_M$ are pseudorandomly independent even though they originate from the same master key and the same HKDF computation.

## 7. Summary

A Key Derivation Function addresses the key-reuse vulnerability in EtM by transforming a single master key into **domain-separated, pseudorandomly independent subkeys** for each component. This ensures that:

1. The MAC key $K_M$ is computationally hidden from encryption oracle queries, defeating the confidentiality attack.
2. The MAC tag cannot be extended without the MAC key, defeating the integrity attack.
3. The construction becomes generically secure, reducing EtM with shared key + KDF to the same proof as EtM with truly independent keys.
