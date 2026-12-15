# Problem 2, Question F — Using a Key Derivation Function to Fix Same-Key EtM

## The Problem Recap

In Question E, the attack exploited the fact that **CBC-Encrypt and CBC-MAC both apply the same block cipher $E_k$ under the same key $k$**. This shared key enabled algebraic correlations — specifically, the identity $E_k(E_k(M_1) \oplus E_k(M_1)) = E_k(\mathbf{0})$ that caused the CBC-MAC tag of the ciphertext to collapse to a constant for a large class of messages. The attack is a structural collision: the internal computation of the encryption and the MAC share the same permutation under the same key.

## The Solution: Key Derivation

Instead of using the raw master key $k$ directly for both CBC-Encrypt and CBC-MAC, we introduce a **Key Derivation Function (KDF)**. A KDF is a deterministic algorithm that takes a master key (or shared secret) and a domain-separation label, and outputs domain-specific subkeys.

Formally, let:
- $k_{\mathsf{master}} \xleftarrow{\$} \{0,1\}^{\lambda}$ be a uniformly random master key.
- $\mathsf{KDF}: \{0,1\}^\lambda \times \{0,1\}^* \to \{0,1\}^{\lambda_E} \times \{0,1\}^{\lambda_M}$ be a key derivation function that, given a master key and a label, outputs a pair of independent subkeys.

### Construction

The EtM scheme is modified as follows:

$$
\begin{aligned}
(k_E, k_M) &\leftarrow \mathsf{KDF}(k_{\mathsf{master}}, \text{"AE-EtM-CBC"}).
\end{aligned}
$$

Then:
- **CBC-Encrypt** uses key $k_E$ (the encryption subkey).
- **CBC-MAC** uses key $k_M$ (the MAC subkey).

### Required Properties of the KDF

The KDF must satisfy:

1. **Key independence:** If the KDF is built from a PRF (e.g., HKDF based on HMAC), then for distinct labels, the derived keys are computationally indistinguishable from independent uniform random keys. This means $k_E$ and $k_M$ are independent and each is indistinguishable from $\{0,1\}^\lambda$.

2. **Domain separation:** The label string (e.g., `"AE-EtM-CBC"`) ensures that the encryption key derivation and the MAC key derivation operate in **distinct domains**. No algebraic relationship between $k_E$ and $k_M$ can be exploited by an adversary.

3. **Pseudorandomness:** If the underlying PRF is secure, then for an adversary who does not know $k_{\mathsf{master}}$, the derived keys $(k_E, k_M)$ are indistinguishable from two independent random keys.

### Concrete Example: HKDF

A standard construction is **HKDF** (RFC 5869), which uses HMAC as its PRF:

$$
\begin{aligned}
\mathsf{PRK} &\leftarrow \mathsf{HMAC\text{-}Hash}(k_{\mathsf{master}}, \text{""}) \quad \text{(Extract)} \\
k_E &\leftarrow \mathsf{HMAC\text{-}Hash}(\mathsf{PRK},\, 0\|\text{"AE-EtM-CBC"\|0x01}) \quad \text{(Expand)} \\
k_M &\leftarrow \mathsf{HMAC\text{-}Hash}(\mathsf{PRK},\, 0\|\text{"AE-EtM-CBC"\|0x02}) \quad \text{(Expand)}
\end{aligned}
$$

The different counter bytes (0x01 vs 0x02) and the domain label ensure $k_E$ and $k_M$ are pseudorandomly independent.

## Why This Fixes the Attack

The attacks from Question E relied on an **algebraic relationship** between the key used by CBC-Encrypt and the key used by CBC-MAC. Specifically:

- The INT-CTXT forgery used the fact that the **same permutation** $E_k$ was applied by both the encryption and the MAC, leading to the cancellation $E_k(C_1) \oplus E_k(C_1) = \mathbf{0}$.
- The IND-CPA attack used the fact that the adversary could use the tag (computed under $k$) to verify computations involving the ciphertext (also computed under $k$).

With derived independent keys:
- CBC-Encrypt computes $C_1 = E_{k_E}(M_1 \oplus IV)$ and $C_2 = E_{k_E}(M_2 \oplus C_1)$.
- CBC-MAC computes $\tau = E_{k_M}(C_2 \oplus E_{k_M}(C_1))$.

The cancellation $E(k) \oplus E(k) = \mathbf{0}$ **no longer occurs**, because the two block cipher calls use different keys: $E_{k_E}$ for encryption and $E_{k_M}$ for MAC. The expression becomes:

$$\text{CBC-MAC}_{k_M}(C) = E_{k_M}(C_2 \oplus E_{k_M}(C_1)) = E_{k_M}(E_{k_E}(M_2 \oplus C_1) \oplus E_{k_M}(C_1)).$$

This does **not** simplify to a constant. The two PRP outputs $E_{k_E}(\cdot)$ and $E_{k_M}(\cdot)$ are independent permutations (under the PRF assumption on the KDF), and no cancellation or structural shortcut exists.

### Impact on the INT-CTXT Attack

The forgery construction from Question E no longer works:
- The adversary queries $M^0 = \mathbf{0}\|\mathbf{0}$, receives $(C^0, \tau^0)$.
- The tag $\tau^0 = \text{CBC-MAC}_{k_M}(C^0)$ is now a value determined by $k_M$, independent of the encryption key $k_E$.
- When the adversary constructs $C^1$ for a different message $x\|\mathbf{0}$, the CBC-MAC of $C^1$ under $k_M$ is $E_{k_M}(E_{k_E}(x \oplus IV') \oplus E_{k_M}(E_{k_E}(x \oplus IV')))$.
- This value is **not equal** to $\tau^0$ (which is based on $k_E(\mathbf{0})$ inputs and outputs), because the inputs and outputs under the independent permutation $E_{k_M}$ are unrelated.
- Thus $\mathsf{Vfy}_{k_M}(C^1, \tau^0)$ fails with overwhelming probability, and the forgery fails.

### Impact on the IND-CPA Attack

The distinguishing attack from Question E no longer works:
- The tag $\tau^{\mathsf{query}}$ computed under $k_M$ is independent of the ciphertext $C^{\mathsf{query}}$ produced under $k_E$ (from the PRF-security of the KDF).
- The adversary cannot use $\tau^{\mathsf{query}}$ to verify the structure of $C^\star$ under $k_E$, because the two keys are pseudorandomly independent.
- The tag reveals no information about the ciphertext blocks, because CBC-MAC under $k_M$ is a secure MAC on the ciphertexts, and the adversary has no advantage in computing $E_{k_M}$ or $E_{k_E}$.

## Formal Argument

Let $\mathcal{AE}_{\mathsf{KDF}}$ be the KDF-based EtM scheme. Suppose an adversary $\mathcal{A}$ breaks either IND-CPA or INT-CTXT of $\mathcal{AE}_{\mathsf{KDF}}$. We can construct adversaries $\mathcal{B}_1$ and $\mathcal{B}_2$ as follows:

1. **Reduction to key independence:** $\mathcal{B}_1$ distinguishes the real scheme from an ideal one where $k_E$ and $k_M$ are replaced by truly independent uniform random keys. If the KDF is a secure PRF-based KDF, this distinguishing advantage is negligible (by the pseudorandomness of the derived keys).

2. **Reduction to component security:** In the ideal scheme where $k_E$ and $k_M$ are independent, the problem reduces to Question D: CBC-Encrypt under $k_E$ is IND-CPA secure, and CBC-MAC under $k_M$ is EUF-CMA secure (for fixed-length messages), and the EtM composition is generically secure under independent keys. The advantage is bounded by $\mathsf{Adv}^{\mathsf{ind\text{-}cpa}}_{\mathcal{SE}}(\mathcal{B}_1) + \mathsf{Adv}^{\mathsf{euf\text{-}cma}}_{\mathcal{MAC}}(\mathcal{B}_2)$, both negligible.

By the triangle inequality, the advantage of $\mathcal{A}$ against $\mathcal{AE}_{\mathsf{KDF}}$ is negligible, establishing the security of the KDF-based construction.

## Summary

| Aspect | Same Key | KDF-Derived Keys |
|--------|----------|-------------------|
| Key relationship | $k_E = k_M = k$ | $k_E, k_M$ pseudorandomly independent |
| Algebraic cancellation | $E_k(x) \oplus E_k(x) = \mathbf{0}$ | $E_{k_E}(x) \oplus E_{k_M}(y)$ does not cancel |
| INT-CTXT | Broken (advantage = 1) | Secure (reduces to EUF-CMA of CBC-MAC) |
| IND-CPA | Broken (advantage $\approx 1/2$) | Secure (reduces to IND-CPA of CBC-Enc + EUF-CMA) |
| Generic security | No | Yes (by the proof in Question D) |

The use of a KDF with domain separation labels **eliminates the algebraic correlation** between the two components by ensuring their keys are pseudorandomly independent. This restores the generic security of the EtM composition as proven in Question D.
