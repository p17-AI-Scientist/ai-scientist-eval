# Problem 2F: Using a Key Derivation Function to Fix EtM

## The Problem

In Problem 2E, the EtM construction with CBC-encryption and CBC-MAC failed because **both components used the same key** $k$. The root cause was that the block cipher $E_k$ was used in both the encryption and the MAC, creating an **algebraic relationship** between their outputs:

- For messages ending in $0^n$, the ciphertext blocks satisfied $c_2 = E_k(c_1)$, so the MAC tag became $\tau = E_k(E_k(c_1) \oplus c_2) = E_k(0^n)$ — a constant.
- The same block cipher key $k$ was available to the adversary through both channels, enabling the cross-key attacks on confidentiality and integrity.

## The Solution: Key Derivation Function

A **Key Derivation Function (KDF)** takes a single **master key** and produces **independent subkeys** for each component. Formally:

$$k_E \leftarrow \text{KDF}(K, \ell_E), \quad k_M \leftarrow \text{KDF}(K, \ell_M)$$

where:
- $K \in \{0,1\}^\lambda$ is a uniformly random **master key** of security parameter length $\lambda$.
- $\ell_E, \ell_M$ are **domain separation labels** — distinct, fixed strings that distinguish the purpose of each derived key.
- The KDF outputs $k_E \in \{0,1\}^{\lambda_E}$ for encryption and $k_M \in \{0,1\}^{\lambda_M}$ for the MAC.

### How the KDF Is Used

The revised EtM scheme is:

1. **Master key generation:** Generate a single master key $K \in_R \{0,1\}^\lambda$.
2. **Key derivation:** Compute $k_E = \text{KDF}(K, \ell_E)$ and $k_M = \text{KDF}(K, \ell_M)$ for distinct labels $\ell_E \ne \ell_M$ (e.g., $\ell_E = \text{"CBC-ENC"}$, $\ell_M = \text{"CBC-MAC"}$).
3. **EtM encryption:** Use CBC-encryption with key $k_E$ and CBC-MAC with key $k_M$.

### Why This Fixes the Attacks

**Attack 1 (IND-CPA confidentiality) is neutralized:**

In Problem 2E, the attack relied on the fact that for messages $(m_1, 0^n)$, the ciphertext block relation $c_2 = E_{k_E}(c_1)$ forced the MAC tag to be $\tau = E_{k_M}(E_{k_M}(c_1) \oplus c_2) = E_{k_M}(0^n)$. With independent keys, this algebraic relationship **does not hold** between the encryption and MAC operations:

- The encryption with key $k_E$ produces $c_2 = E_{k_E}(c_1)$.
- The MAC tag is computed with a **completely different key** $k_M$:
  $$\tau = E_{k_M}(E_{k_M}(c_1) \oplus c_2)$$
- The adversary who knows $k_E$ (or rather, who observes ciphertexts under $k_E$) cannot compute $E_{k_M}(\cdot)$, because $k_M$ is derived independently from $K$ and is pseudorandomly independent of $k_E$.

Under the standard assumption that the KDF produces pseudorandomly independent keys, the adversary cannot distinguish $\tau$ from a random string. The tag no longer reveals whether the second message block is $0^n$ or any other value, so the distinguishing attack fails.

**Attack 2 (INT-CTXT integrity) is neutralized:**

In Problem 2E, the IV modification attack worked because the same key allowed the adversary to understand the exact structure of how ciphertext blocks related to the plaintext. With independent keys:

- The tag $\tau = E_{k_M}(E_{k_M}(c_1) \oplus c_2)$ is a pseudorandom function of $(c_1, c_2)$ with key $k_M$.
- Modifying the IV does not affect $c_1, c_2$, so the tag remains valid **only if the tag was already valid** — which the adversary cannot produce for a new $(c_1, c_2)$ pair.
- More importantly, since $k_M$ is pseudorandomly independent of $k_E$, the adversary who can observe encryption queries has no way to forge a tag for a *new* ciphertext pair $(c_1^*, c_2^*)$ without the MAC key.
- The attack in Problem 2E specifically relied on the tag for $(m_1, 0^n)$ being constant ($E_k(0^n)$), which was a consequence of the shared key. With independent keys, the tag for messages $(m_1, 0^n)$ is $E_{k_M}(E_{k_M}(c_1) \oplus E_{k_E}(c_1))$, which is **not** a constant — it depends on $c_1 = E_{k_E}(m_1 \oplus IV)$, which varies with $m_1$.

Thus, no simple forgery exists. The adversary would need to break the SUF-CMA security of CBC-MAC under key $k_M$, which is assumed to be hard.

### Security Assumptions on the KDF

For this construction to be secure, the KDF must satisfy:

1. **Pseudorandom key independence:** Given $\text{KDF}(K, \ell_E)$ and $\text{KDF}(K, \ell_M)$ for $\ell_E \ne \ell_M$, the pair $(k_E, k_M)$ is computationally indistinguishable from two uniformly random independent keys. This holds for standard KDF constructions such as:
   - **HKDF** (HMAC-based Key Derivation Function) with domain separation labels.
   - **HMAC(K, "label")** with distinct labels.
   - **Scrypt**, **Argon2**, or **PBKDF2** with distinct domain labels.

2. **Domain separation:** The labels $\ell_E$ and $\ell_M$ must be distinct. If $\ell_E = \ell_M$, the KDF could produce identical keys, reintroducing the same vulnerability.

### Resulting Security

With a secure KDF and independent subkeys $k_E$ and $k_M$:
- CBC-encryption with key $k_E$ and random IV remains IND-CPA secure.
- CBC-MAC with key $k_M$ and fixed-length inputs remains SUF-CMA secure.
- By the proof in Problem 2D, EtM with these independent, secure components is **generically IND-CCA2 secure**.

The KDF effectively "decouples" the two primitive schemes, restoring the independence of their keys that the generic security proof requires.
