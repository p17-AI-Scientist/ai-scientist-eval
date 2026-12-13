# Problem 2F: Using a Key Derivation Function to Fix the EtM Key-Reuse Problem

## 1. Recap of the Problem from Question E

In Question E, the EtM construction used a **single shared key** $k$ for both CBC-encryption and CBC-MAC. This caused two failures:

- **Integrity failure:** The CBC-MAC tag for $m = 0^n$ evaluated to $E_k(0^n)$ because $E_k(IV) \oplus E_k(IV \oplus 0^n) = 0$, allowing a message-extension forgery.
- **Confidentiality failure:** The tag $E_k(0^n)$ was constant and independent of the IV, so it revealed whether the plaintext was the all-zero block.

In both cases, the root cause was that the **same key** $k$ was used in both $E_k$ operations within CBC-encryption and CBC-MAC, creating algebraic dependencies (cancellations) that an adversary could exploit.

## 2. The KDF-Based Solution

A **Key Derivation Function** (KDF) takes a master key (or shared secret) and derives multiple independent subkeys, each suitable for a specific cryptographic primitive. Formally, let:

- $\mathsf{KDF} : \{0,1\}^{k_{\mathsf{master}}} \times \{0,1\}^* \to \{0,1\}^{k_{\mathsf{block}}}$ be a deterministic function that maps a master key and a domain-separation label to a subkey.
- The domain-separation label is a public string (e.g., `"enc"` or `"mac"`) that identifies the purpose of the derived key.

### Construction

Given a master key $K \xleftarrow{R} \{0, 1\}^{k_{\mathsf{master}}}$, the fixed EtM construction is:

1. **Derive two independent subkeys:**
   $$k_E = \mathsf{KDF}(K, \texttt{"enc"}) \quad\text{and}\quad k_M = \mathsf{KDF}(K, \texttt{"mac"}).$$

2. **CBC-encryption** uses $k_E$:
   $$c_i = E_{k_E}(c_{i-1} \oplus m_i).$$

3. **CBC-MAC** uses $k_M$:
   $$t_i = E_{k_M}(t_{i-1} \oplus B_i).$$

The AE encryption algorithm is unchanged: $\mathsf{Enc}(m) = (c, T)$ where $c$ is CBC-encrypted under $k_E$ and $T = \mathsf{CBCMAC}_{k_M}(c)$ is the CBC-MAC of the ciphertext under $k_M$. Decryption first verifies $T$ under $k_M$, then decrypts under $k_E$.

## 3. Why the KDF Fixes the Integrity Attack

In the Question E integrity attack, the adversary exploited the **cancellation**:

$$E_k(IV) \oplus E_k(IV \oplus m) = 0 \quad\text{when } m = 0^n.$$

With the KDF-based construction, the two $E_k$ operations use **different keys**:

$$E_{k_M}(IV) \oplus E_{k_E}(IV \oplus 0^n) = E_{k_M}(IV) \oplus E_{k_E}(IV).$$

Since $k_M \neq k_E$ (guaranteed by domain separation in the KDF), there is **no algebraic cancellation** between $E_{k_M}(IV)$ and $E_{k_E}(IV)$. The term $E_{k_M}(IV) \oplus E_{k_E}(IV)$ is not zero and has no special structure, so:

- The CBC-MAC tag $T = E_{k_M}(E_{k_M}(IV) \oplus E_{k_E}(IV))$ is **not constant** and does not equal $E_{k_M}(0)$.
- The message-extension forgery fails because appending a block and reusing the tag no longer produces a valid CBC-MAC. Specifically, the second-round CBC-MAC computation uses the tag as a plaintext block input, but the tag was computed under $k_M$ and involves no relationship to $E_{k_E}$, so no cancellation occurs.

More precisely, in the original attack, the forgery relied on:

$$E_{k_M}(T \oplus c_2) = E_{k_M}(E_k(0^n) \oplus E_k(0^n)) = E_{k_M}(0^n),$$

where the cancellation $T \oplus T = 0$ held because $T$ served as both the previous MAC output and the new plaintext block. With the KDF, $T$ is no longer equal to $E_{k_E}(\text{anything})$, so $T \oplus c_2 \neq 0$ and the forged tag does not verify.

## 4. Why the KDF Fixes the Confidentiality Attack

In the Question E confidentiality attack, the adversary used the fact that for $m = 0^n$:

$$T = E_k(E_k(IV) \oplus E_k(IV \oplus 0^n)) = E_k(0^n),$$

a constant independent of $IV$. With the KDF:

$$T = E_{k_M}(E_{k_M}(IV) \oplus E_{k_E}(IV \oplus m)).$$

Now, $E_{k_M}(IV)$ and $E_{k_E}(IV \oplus m)$ are outputs of **different** block ciphers (under different keys), so they are **independent pseudorandom values**. Their XOR is not structured in any way that would cause $T$ to be constant or to reveal $m$:

- When $m = 0^n$: $T = E_{k_M}(E_{k_M}(IV) \oplus E_{k_E}(IV))$, which is a pseudorandom value because it involves the XOR of two independent PRP outputs.
- When $m = \Delta \neq 0^n$: $T = E_{k_M}(E_{k_M}(IV) \oplus E_{k_E}(IV \oplus \Delta))$, which is also a pseudorandom value, indistinguishable from the $m = 0^n$ case.

Since $E_{k_M}$ is a PRP, the value $E_{k_M}(E_{k_M}(IV) \oplus E_{k_E}(IV \oplus m))$ is computationally indistinguishable from a random string for both $m = 0^n$ and $m = \Delta$, because the input to the outer $E_{k_M}$ is uniformly random in both cases (being the XOR of two independent PRP outputs). The adversary gains **no advantage** in distinguishing encryptions of $0^n$ from encryptions of $\Delta$:

$$\mathbf{Adv}_{\Pi_{\mathsf{EtM}}^{\mathsf{KDF}}}^{\mathsf{ind-cpa}}(\mathcal{A}) \leq \mathbf{Adv}_{\Pi_E}^{\mathsf{ind-cpa}}(\mathcal{A}_E) + \mathbf{Adv}_{\Pi_M}^{\mathsf{euf-cma}}(\mathcal{A}_M) + \mathsf{negl}(\lambda),$$

which is negligible.

## 5. KDF Design Considerations

For the solution to be secure, the KDF must satisfy the following:

1. **Independence:** For distinct labels $\ell_1 \neq \ell_2$, the derived keys $k_1 = \mathsf{KDF}(K, \ell_1)$ and $k_2 = \mathsf{KDF}(K, \ell_2)$ are computationally independent, even if the master key $K$ is the only input. A standard construction is HKDF:

   $$k_i = \mathsf{HKDF}(\text{key} = K, \text{salt} = 0^{\mathsf{hash\_len}}, \text{info} = \ell_i),$$

   where $\mathsf{HKDF}(K, 0, \ell_i) = \mathsf{HMAC}(K, \ell_i \parallel 0x01) \parallel \dots$

2. **Domain separation:** The labels $\texttt{"enc"}$ and $\texttt{"mac"}$ must be **distinct and unambiguous**, preventing label collision. More robust designs use longer, canonical labels such as `"CBC-ENC-v1"` and `"CBC-MAC-v1"`.

3. **Key-size alignment:** The derived keys must be exactly the key size required by $E_k$. If the KDF produces keys of the same bit length as the block cipher key, no additional processing is needed.

## 6. Summary

| Aspect | Without KDF (key reuse) | With KDF (key separation) |
|---|---|---|
| **Keys** | $k_E = k_M = k$ | $k_E = \mathsf{KDF}(K, \texttt{"enc"})$, $k_M = \mathsf{KDF}(K, \texttt{"mac"})$ |
| **Integrity** | Cancellation: $E_k(IV) \oplus E_k(IV) = 0$ | No cancellation: $E_{k_M}(IV) \oplus E_{k_E}(IV)$ is random |
| **Confidentiality** | Tag for $0^n$ is constant $E_k(0^n)$ | Tag is pseudorandom for all messages |
| **Overall security** | Fails both IND-CPA and INT-CTXT | Achieves AE security (reduces to independent component security) |

**Conclusion:** A KDF with domain separation resolves the key-reuse problem by ensuring that CBC-encryption and CBC-MAC operate under independent keys. This eliminates the algebraic dependencies between the two primitives that enabled both the integrity forgery and the confidentiality attack in Question E. The resulting EtM construction with KDF-derived keys is generically secure, as proved in Question D.
