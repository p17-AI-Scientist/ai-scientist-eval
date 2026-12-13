# Problem 2: Authenticated Encryption (AE) and Generic Composition

## Question F: Using a Key Derivation Function to Fix Key-Reuse in EtM

---

### The Problem (Recap)

In the EtM example of Question E, a single key $k$ was used for both CBC-encryption and CBC-MAC. This caused the block cipher outputs of the two components to be correlated, allowing the MAC tag value $E_k(0^n)$ to be repurposed as a ciphertext block and as a valid MAC tag for a different ciphertext — breaking both IND-CPA and INT-CTXT.

### The Fix: Key Derivation

A **Key Derivation Function (KDF)** takes a master key (or key material) and derives multiple independent subkeys. In our EtM construction, we derive two independent keys:

$$
\begin{aligned}
k_E &= \text{KDF}(k, \text{domain\_separator}_E) \\
k_M &= \text{KDF}(k, \text{domain\_separator}_M)
\end{aligned}
$$

where $\text{domain\_separator}_E$ and $\text{domain\_separator}_M$ are distinct, publicly known labels (e.g., `"encryption-key"` and `"mac-key"`), ensuring that $k_E$ and $k_M$ are pseudorandomly independent even though they both derive from the same master key $k$.

A concrete instantiation uses HMAC or HKDF:

$$
\begin{aligned}
k_E &= \text{HMAC-Hash}(k, \text{"encryption-key"}) \\
k_M &= \text{HMAC-Hash}(k, \text{"mac-key"})
\end{aligned}
$$

### How This Addresses the Vulnerability

The attack in Question E relied on a **structural cross-correlation** between the encryption and MAC operations:

1. **The tag $t = E_k(0^n)$ is also a valid ciphertext block.** This happened because the tag was computed as $E_k$ of some input, and the ciphertext block is also $E_k$ of some input — using the **same** $k$. With independent keys, the tag is computed as $E_{k_M}$ of some input while the ciphertext block is $E_{k_E}$ of some input. The tag value $E_{k_M}(\cdot)$ is a pseudorandom block under $k_M$ and has no relationship to $E_{k_E}(\cdot)$ under $k_E$ (assuming the KDF makes $k_E$ and $k_M$ indistinguishable from random).

2. **The constant tag $E_k(0^n)$ for message $0^n$.** With $k_M$ distinct from $k_E$, the tag for $m = 0^n$ becomes:

   $$t = E_{k_M}(E_{k_E}(0^n \oplus \text{IV}) \oplus E_{k_M}(\text{IV}))$$

   This is **not** a constant. It varies with the IV (because both $E_{k_E}(\text{IV})$ and $E_{k_M}(\text{IV})$ change with IV, and their XOR is not zero). The adversary can no longer learn a fixed tag from a pre-query and use it to distinguish the challenge.

3. **The ciphertext forgery fails.** The adversary learns $t = E_{k_M}(\dots)$, but attempting to use this as a ciphertext block requires decrypting it with $E_{k_E}^{-1}$, which is a completely unrelated operation under a different key. There is no guarantee that $E_{k_E}^{-1}(E_{k_M}(\dots))$ produces a valid plaintext, nor that any new ciphertext-tag pair passes verification under $k_M$.

### Security Justification

Under the standard assumption that the KDF outputs pseudorandom, independent keys (formally, the KDF is a secure pseudorandom function in the multi-key setting), the derived keys $k_E$ and $k_M$ are computationally indistinguishable from independently random keys. Therefore, the EtM construction with derived keys is generically secure by the proof in Question D: the encryption scheme $(\text{CBC}_E, k_E)$ is IND-CPA secure and the MAC scheme $(\text{CBC-MAC}, k_M)$ is SUF-CMA secure, and EtM composed with independent keys is AE-secure.

---

### Summary

| Aspect | Before KDF | After KDF |
|--------|-----------|-----------|
| Keys | $k_E = k_M = k$ (same key) | $k_E = \text{KDF}(k, \text{"enc"})$, $k_M = \text{KDF}(k, \text{"mac"})$ |
| Tag for $m = 0^n$ | Constant $E_k(0^n)$ | Varies with IV: $E_{k_M}(E_{k_E}(0^n \oplus \text{IV}) \oplus E_{k_M}(\text{IV}))$ |
| Cross-key reuse | Tag $E_k(0^n)$ is also a valid ciphertext block $E_k(0^n)$ | Tag $E_{k_M}(\cdot)$ and ciphertext block $E_{k_E}(\cdot)$ use unrelated keys |
| IND-CPA | Broken (advantage 1/2) | Secure (reduces to IND-CPA of CBC-encryption) |
| INT-CTXT | Broken (advantage $\approx 1$) | Secure (reduces to SUF-CMA of CBC-MAC) |

Using a KDF ensures that the EtM construction works with the same master key while achieving the key independence required for generic security.
