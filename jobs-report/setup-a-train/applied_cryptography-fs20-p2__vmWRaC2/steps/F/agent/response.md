

# Question F: Key Derivation for Secure EtM

## Problem Analysis
In the EtM example from Question E, the failure of security (both IND-CPA and INT-CTXT) was caused by **key reuse**. Specifically, the same key $k$ was used for the block cipher in the encryption scheme (CBC-ENC) and the block cipher in the MAC scheme (CBC-MAC). This created an algebraic dependency between the ciphertext $c$ and the authentication tag $\tau$ (e.g., $\tau = E_k(C)$), which an adversary could exploit to distinguish or forge ciphertexts.

Generic composition proofs (like the one for EtM in Question D) rely on the assumption that the encryption key $k_E$ and the MAC key $k_M$ are **independent**.

## Solution using a Key Derivation Function (KDF)

A Key Derivation Function (KDF) can be used to generate independent subkeys from a single master key, thereby restoring the independence required for generic security.

### Mechanism
Let $k$ be a master key of sufficient entropy. Instead of using $k$ directly for both components, we derive two distinct keys:
1.  $k_E \leftarrow \text{KDF}_1(k)$ used for the symmetric encryption scheme $\Pi_E$.
2.  $k_M \leftarrow \text{KDF}_2(k)$ used for the MAC scheme $\Pi_M$.

Ideally, $\text{KDF}_1$ and $\text{KDF}_2$ use different domain separation tags (e.g., "encryption" and "MAC") to ensure the derived keys are pseudorandom and independent.

### Restoration of Security

**1. Restoring Confidentiality (IND-CPA)**
*   **Issue Resolved:** In the broken scheme, the tag $\tau$ was computed as $E_k(C)$. An adversary seeing $C$ could easily verify this relation using knowledge of $k$ (or the primitive $E$), breaking indistinguishability.
*   **KDF Effect:** With independent keys, the tag is now $\tau = \text{Tag}_{k_M}(c)$. Since $k_M$ is derived independently of $k_E$, the tag is computed using a primitive keyed with an unknown key relative to the encryption operations. The algebraic link $\tau = E_{k_E}(C)$ is broken. The tag $\tau$ now appears as a pseudorandom string to any adversary who only has access to the encryption component or knows $k_E$, satisfying the IND-CPA requirement.

**2. Restoring Integrity (INT-CTXT)**
*   **Issue Resolved:** In the broken scheme, an adversary could modify the ciphertext $c$ and predict the change in the tag $\tau$ because both depended on the same primitive $E_k$.
*   **KDF Effect:** With independent keys, the integrity of the ciphertext relies on the MAC keyed with $k_M$. If an adversary modifies the ciphertext $c$ to $c'$, the resulting tag must be $\text{Tag}_{k_M}(c')$. Since the adversary does not know $k_M$, they cannot compute the valid tag $\tau'$ for the modified ciphertext. The differential properties of the encryption primitive $E_{k_E}$ do not help in predicting outputs of the MAC primitive $E_{k_M}$. Thus, the adversary cannot forge a valid ciphertext, preserving INT-CTXT security.

## Conclusion
By using a KDF to expand the master key into independent subkeys $k_E$ and $k_M$, we satisfy the **independence assumption** required for the generic composition of encryption and MAC. This breaks the structural algebraic links that lead to the vulnerabilities demonstrated in Question E, thereby restoring both confidentiality and integrity for the EtM construction.