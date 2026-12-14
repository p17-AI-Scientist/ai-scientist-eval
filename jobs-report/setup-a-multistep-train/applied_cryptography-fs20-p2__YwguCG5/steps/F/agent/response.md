

### Usage of a Key Derivation Function (KDF)

To address the security issues arising from using the same key for both the encryption and MAC schemes, a **Key Derivation Function (KDF)** is used to derive independent subkeys from a single master key $K_{master}$.

**Procedure:**
1.  Derive the encryption key: $k_E \leftarrow \text{KDF}(K_{master}, \text{"encryption"})$.
2.  Derive the MAC key: $k_M \leftarrow \text{KDF}(K_{master}, \text{"mac"})$.
3.  Use $k_E$ for the symmetric encryption scheme and $k_M$ for the MAC scheme.

**Reasoning:**
The vulnerabilities in the EtM example (Question E) relied on the algebraic properties of using the same block cipher $E_K$ for both operations. Specifically, the tag computation involved terms like $E_K(C_1)$, and the encryption involved terms like $C_2 = E_K(\dots)$. This allowed an adversary to force cancellations such as $E_K(C_1) \oplus E_K(C_1) = 0$, which led to constant tags (breaking confidentiality) and valid forgeries (breaking integrity).

By deriving independent keys $k_E$ and $k_M$:
1.  The ciphertext blocks are computed using $k_E$: $C_i = E_{k_E}(\dots)$.
2.  The MAC tag is computed using $k_M$: $t = E_{k_M}(\dots)$.

The specific cancellation $E_K(C_1) \oplus E_K(C_1) = 0$ is no longer possible because the terms are encrypted under different keys ($k_E$ vs $k_M$). The adversary cannot manipulate the encryption output ($C_2$ under $k_E$) to affect the internal state of the MAC computation ($E_{k_M}(C_1)$ under $k_M$) in a predictable way, as $E_{k_E}$ and $E_{k_M}$ are independent pseudorandom permutations. This breaks the algebraic attack, restoring IND-CPA security (by preventing constant tags) and INT-CTXT security (by preventing forgery via algebraic manipulation).