

# Question F: Using a Key Derivation Function (KDF)

## The Root Cause of the Failure
The vulnerabilities identified in Question E arose because the **Encrypt-then-MAC (EtM)** construction used the **same secret key** $K$ for both the CBC-mode encryption and the CBC-MAC. This key reuse created an algebraic correlation between the internal states of the two algorithms. Specifically, the encryption intermediate values (which become the ciphertext blocks) and the MAC intermediate values (which become the tag blocks) were computed using the same permutation key. This allowed an adversary to equate ciphertext blocks with MAC blocks (e.g., $c_2 = t_1$), leading to both confidentiality breaches and trivial forgeries.

## The Solution: Key Derivation
A Key Derivation Function (KDF) resolves this by deriving independent keys from a single master key. This process is often called **domain separation**.

### Procedure
Instead of using the master key $K_{master}$ directly for both operations, the EtM scheme uses the following process:

1. **Derivation:** Upon initialization, the system computes two separate keys using the KDF with distinct domain separation labels (constants) to ensure the outputs are independent:
   $$
   K_E \leftarrow \text{KDF}(K_{master}, \text{"encryption"})
   $$
   $$
   K_M \leftarrow \text{KDF}(K_{master}, \text{"mac"})
   $$
2. **Application:**
   - The encryption component $\Pi_E$ uses the derived key $K_E$.
   - The MAC component $\Pi_M$ uses the derived key $K_M$.

## Security Reasoning
Using a KDF restores security for two main reasons:

1. **Pseudorandom Independence:** Cryptographically, a secure KDF behaves like a random oracle or a family of pseudorandom functions. Even though $K_E$ and $K_M$ are derived from the same master secret, they are statistically independent. Knowledge of $K_E$ does not allow an adversary to compute $K_M$, and vice versa.
2. **Breaking Algebraic Correlations:** The attacks in Question E relied on the fact that $E_{K}(x)$ and $E_{K}(y)$ share the same permutation key. By using $K_E$ for encryption and $K_M$ for MAC, the internal values become:
   - $c_2 = E_{K_E}(\dots)$
   - $t_1 = E_{K_M}(\dots)$
   
   Since $K_E \neq K_M$, there is no predictable relationship between $c_2$ and $t_1$. The tag no longer leaks information about the ciphertext blocks (preserving IND-CPA), and the ciphertext structure is no longer malleable in a way that allows trivial tag recovery (preserving INT-CTXT).

**Conclusion:** The KDF effectively decouples the symmetric encryption and the MAC scheme, ensuring that the EtM composition remains secure even if the keys are derived from a single shared secret.