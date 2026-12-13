# Problem 2, Question F — Using a Key Derivation Function to Fix EtM with Key Reuse

## 1. The Problem

In Question E, the EtM construction failed because the **same key** $k$ was used for both the CBC-mode encryption $\Pi_E$ and the CBC-MAC $\Pi_M$. This key reuse created a structural vulnerability: for messages $m = (0^n, m_2)$ in the restricted message space $\mathcal{M}$, the CBC-MAC tag on the ciphertext simplified to

\[
\tau = F_k(F_k(0^n) \oplus c_2),
\]

where the tag depends **only on $c_2$** and the constant $\gamma = F_k(0^n)$. Because the tag does not bind to the IV $v$ or the first ciphertext block $c_1$, an attacker could transfer a tag from one ciphertext's $c_2$ block to another ciphertext's $(v, c_1)$ pair, producing valid forgeries.

The root cause is that the block cipher $F_k$ is used in **both** the encryption and the MAC with the same key, creating algebraic relationships between the two CBC computations that the attacker can exploit.

## 2. The KDF Solution

A **Key Derivation Function** (KDF) maps a single master key to multiple independent subkeys. Using a KDF, the EtM scheme generates **separate keys** for encryption and MAC from a single master key.

### 2.1 Construction

Let $\text{KDF} : \{0,1\}^{\lambda} \times \{0,1\}^{\*} \to \{0,1\}^{n}$ be a keyed or unkeyed KDF (e.g., HKDF, PBKDF2, or a simple construction like $\text{KDF}(k_{\text{master}} \,\|\, \text{"enc"}) \,\|\, \text{KDF}(k_{\text{master}} \,\|\, \text{"mac"})$).

The fixed-key EtM scheme is replaced by:

- **Key generation:** Given a master key $k_{\text{master}} \xleftarrow{\$} \{0,1\}^{\lambda}$:
  \[
  k_E = \text{KDF}(k_{\text{master}}, \text{"enc"}), \qquad k_M = \text{KDF}(k_{\text{master}}, \text{"mac"}).
  \]
  The two subkeys $k_E$ and $k_M$ are independent (under standard KDF security assumptions).

- **Encryption:** Use $\Pi_E$ with key $k_E$. For $m = (0^n, m_2)$:
  \[
  c_1 = F_{k_E}(v \oplus 0^n) = F_{k_E}(v), \qquad c_2 = F_{k_E}(c_1 \oplus m_2).
  \]

- **Tag:** Use $\Pi_M$ with key $k_M$. Compute CBC-MAC on $(v, c_1, c_2)$:
  \[
  z_0 = 0^n, \quad z_1 = F_{k_M}(v), \quad z_2 = F_{k_M}(z_1 \oplus c_1), \quad z_3 = F_{k_M}(z_2 \oplus c_2).
  \]

- **Output:** $(v, c_1, c_2, \tau)$ where $\tau = z_3$.

### 2.2 Why this fixes the vulnerability

Under key separation, the simplification that caused the attack **no longer occurs**:

- In the original attack, the key structural simplification relied on the fact that $c_1 = F_k(v) = z_1$ because **the same key $k$** was used for both encryption and the first block of the MAC. This caused $z_2 = F_k(F_k(v) \oplus c_1) = F_k(F_k(v) \oplus F_k(v)) = F_k(0^n)$.

- With separate keys:
  - $c_1 = F_{k_E}(v)$ is computed using key $k_E$.
  - $z_1 = F_{k_M}(v)$ is computed using key $k_M$.
  - Since $k_E \neq k_M$, we have $c_1 \neq z_1$ (with overwhelming probability, assuming the KDF produces independent keys and $F_{k_E}$ and $F_{k_M}$ are independent PRPs).
  - Therefore, $z_2 = F_{k_M}(z_1 \oplus c_1) = F_{k_M}(F_{k_M}(v) \oplus F_{k_E}(v))$, which does **not** simplify to $F_{k_M}(0^n)$.
  - The tag is $\tau = F_{k_M}(z_2 \oplus c_2) = F_{k_M}(F_{k_M}(F_{k_M}(v) \oplus F_{k_E}(v)) \oplus c_2)$, which depends on **all three** components $v$, $c_1$, and $c_2$. The tag no longer "travels" independently of $v$ and $c_1$.

### 2.3 Security guarantee

With separate keys, the EtM construction achieves generic AE security under the standard assumptions:

- $\Pi_E$ with key $k_E$ is IND-CPA secure, and
- $\Pi_M$ with key $k_M$ is INT-CTXT (EUF-CMA) secure.

By the Bellare–Namprempre generic composition theorem (Question D), EtM with independent keys is provably AE-secure. The KDF ensures independence of the subkeys: under standard KDF assumptions (e.g., the output of the KDF is pseudorandom for each domain-separated label), the adversary cannot exploit any algebraic relationship between $k_E$ and $k_M$.

## 3. Formal Key-Derivation Construction

A concrete and widely-used approach is **HKDF** (HMAC-based KDF, RFC 5869):

\[
\begin{aligned}
\text{PRK} &= \text{HMAC-Hash}(k_{\text{master}}, \text{salt}), \\
k_E &= \text{HKDF-Expand}(\text{PRK}, \text{"enc"}, n), \\
k_M &= \text{HKDF-Expand}(\text{PRK}, \text{"mac"}, n).
\end{aligned}
\]

The domain-separated labels ("enc" and "mac") ensure that the outputs are computationally independent, even though they derive from the same PRK. This is the **domain separation** principle: by including distinct labels in the KDF input, the encryption key and MAC key are guaranteed to be independent, preventing the structural cross-primitive attacks that key reuse enables.

## 4. Summary

| Scenario | Key Usage | Tag Simplifies? | Vulnerable? |
|----------|-----------|-----------------|-------------|
| Original EtM | $k_E = k_M = k$ | Yes: $\tau = F_k(F_k(0^n) \oplus c_2)$ | Yes (Sections 2–3 of Question E) |
| EtM with KDF | $k_E = \text{KDF}(k_{\text{master}}, \text{"enc"})$, $k_M = \text{KDF}(k_{\text{master}}, \text{"mac"})$ | No: $\tau$ depends on $v$, $c_1$, and $c_2$ | No (generic composition theorem applies) |

The KDF addresses the key-reuse issue by providing **domain separation**: it derives cryptographically independent keys from a single master key, ensuring that the algebraic relationships exploited in the key-reuse attack cannot be established across the encryption and MAC components.
