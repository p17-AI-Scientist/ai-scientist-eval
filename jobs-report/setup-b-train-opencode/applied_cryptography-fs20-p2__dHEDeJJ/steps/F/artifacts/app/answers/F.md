# Problem 2 — Authenticated Encryption (AE)

## Question F

---

### 1. The Problem Restated

In the EtM construction of Question E, both CBC encryption and CBC-MAC were keyed with the **same** key $k$, which created an algebraic relationship between the encryption and MAC operations:

- For messages of the form $(m_1, 0^n)$, the CBC-MAC tag simplified to $t = E_k(0^n)$ regardless of the plaintext or IV.
- An adversary could forge valid ciphertexts by reusing ciphertext blocks $(c_1, c_2)$ with a fresh IV, because the tag $t = E_k(c_2 \oplus E_k(c_1))$ verified independently of the IV.

These attacks succeeded because the tag computation and the encryption computation both involved $E_k$ under the same key $k$, so an attacker who understands one operation can reason about the other.

### 2. The Solution: Key Derivation Function (KDF)

A **key derivation function** is a deterministic, pseudorandom function that maps a single high-entropy master key to multiple independent-looking subkeys. Formally, a KDF is a PPT algorithm

$$\mathsf{KDF} : \mathcal{K}_{\mathsf{master}} \times \{0, 1\}^* \;\to\; \mathcal{K}_1 \times \cdots \times \mathcal{K}_m,$$

which, given a master secret $k_{\mathsf{master}}$ and distinct domain separation labels $\mathsf{label}_1, \dots, \mathsf{label}_m$, outputs subkeys $k_1, \dots, k_m$ such that, assuming the underlying KDF behaves as a pseudorandom function, each $k_i$ is pseudorandom and **independent** of the others to any efficient adversary who does not know $k_{\mathsf{master}}$.

A standard construction is based on HKDF (HMAC-based Extract-and-Expand):

$$\begin{aligned}
\mathsf{Salt} &\xleftarrow{\$} \{0,1\}^n, \\
\mathsf{IKM} &= k_{\mathsf{master}}, \\
\mathsf{PRK} &= \mathsf{HMAC\text{-}Hash}(\mathsf{Salt}, \mathsf{IKM}), \\
k_i &= \mathsf{HMAC\text{-}Hash}(\mathsf{PRK}, \; \mathsf{label}_i \,\|\, \texttt{i} \,\|\, \text{length}), \quad i = 1, \dots, m.
\end{aligned}$$

### 3. Application to the EtM Construction

The key generation algorithm of the EtM scheme is modified as follows:

1. **Master key generation.** Generate a single master key $k_{\mathsf{master}} \xleftarrow{\$} \{0,1\}^\lambda$.

2. **Key derivation.** Derive two independent subkeys:
   $$\begin{pmatrix} k_E \\[2pt] k_M \end{pmatrix} \;=\; \mathsf{KDF}(k_{\mathsf{master}},\; (\mathsf{label}_E, \; \mathsf{label}_M)),$$
   where $\mathsf{label}_E$ and $\mathsf{label}_M$ are distinct, fixed domain separation strings (e.g., $\mathsf{label}_E = \text{"enc"}$ and $\mathsf{label}_M = \text{"mac"}$).

3. **The EtM scheme** proceeds exactly as in Question E, but now:
   - CBC encryption uses key $k_E$: $c_1 = E_{k_E}(m_1 \oplus IV),\; c_2 = E_{k_E}(m_2 \oplus c_1)$.
   - CBC-MAC uses key $k_M$: $t = E_{k_M}(c_2 \oplus E_{k_M}(c_1))$.

### 4. Why This Fixes the Attacks

**Confidentiality (IND-CPA) is restored.** The attack from Question E relied on the identity $t = E_k(c_2 \oplus E_k(c_1))$ simplifying to $E_k(0^n)$ because the encryption also used $E_k$. With separate keys:

$$c_2 = E_{k_E}(m_2 \oplus c_1), \qquad t = E_{k_M}(c_2 \oplus E_{k_M}(c_1)).$$

The tag is computed under $E_{k_M}$ while the encryption uses $E_{k_E}$. For messages of the form $(m_1, 0^n)$:
$$c_2 = E_{k_E}(0^n \oplus c_1) = E_{k_E}(c_1),$$
but the tag becomes:
$$t = E_{k_M}\bigl(E_{k_E}(c_1) \oplus E_{k_M}(c_1)\bigr),$$
which does **not** simplify to a constant independent of $c_1$, because $E_{k_E} \neq E_{k_M}$. The algebraic cancellation no longer occurs. An adversary cannot determine $t$ from a reference encryption of $(0^n, 0^n)$ and then distinguish encryptions, because the tag under $k_M$ is pseudorandom and independent of the ciphertext under $k_E$ (formally, by the pseudorandomness of the KDF and the underlying block cipher, the tag gives no information about which plaintext was encrypted).

**Integrity (INT-CTXT) is restored.** The forgery attack from Question E reused $(c_1, c_2)$ under a different IV, relying on the tag still verifying because the tag depended only on $(c_1, c_2)$ under the same key. With separate keys:
$$t = E_{k_M}(c_2 \oplus E_{k_M}(c_1)), \qquad c_1 = E_{k_E}(m_1 \oplus IV), \qquad c_2 = E_{k_E}(m_2 \oplus c_1).$$

While the tag still depends only on $(c_1, c_2)$ and not on $IV$, the ciphertexts $(c_1, c_2)$ are now determined by $k_E$, and the tag by $k_M$ — and these keys are independent. An adversary who obtains one ciphertext $(IV, c_1, c_2, t)$ and tries to forge $(IV', c_1, c_2, t)$ with $IV' \neq IV$ will indeed produce a valid tag. However, the decryption of this forged ciphertext will yield:
$$m_1' = \mathsf{dec}_{k_E}(c_1) \oplus IV' = (m_1 \oplus IV) \oplus IV' = m_1 \oplus IV \oplus IV' \neq m_1, \qquad m_2' = 0^n.$$

**This forged ciphertext is still a valid forgery** in the INT-CTXT sense (the tag verifies and the ciphertext was not produced by the oracle). However, this attack actually highlights a deeper point: **the IV is not included in the MAC input**, which is the root of this particular integrity issue.

### 5. Domain Separation Alone Is Insufficient for INT-CTXT; Full Fix

The KDF with independent keys resolves the confidentiality attack entirely. However, to fully resolve the integrity attack, the EtM construction should be modified to include the IV in the MAC input (as is standard practice in correct EtM):

$$t \;=\; E_{k_M}(IV \,\|\, c_1 \,\|\, c_2), \quad \text{or more generally} \quad t \;=\; \mathsf{Tag}_{k_M}(IV \,\|\, c_1 \,\|\, c_2).$$

With this modification, the forged $(IV', c_1, c_2, t)$ fails verification because the tag was computed over $(IV, c_1, c_2)$, not $(IV', c_1, c_2)$.

### 6. Summary

| Attack | KDF with independent keys (Question E construction) | KDF + include IV in MAC input |
|---|---|---|
| IND-CPA (tag cancellation) | **Fixed.** Tags under $k_M$ no longer cancel with encryption under $k_E$. | Fixed. |
| INT-CTXT (IV replay) | Partially addressed: tag still independent of IV, but tag no longer reveals plaintext structure. | **Fixed.** Tag covers IV, so replaying $(c_1, c_2)$ with a different IV fails verification. |

The KDF addresses the core issue of key reuse by ensuring that the encryption key $k_E$ and the MAC key $k_M$ are computationally independent. This breaks the algebraic relationship between the two operations that enabled both attacks. For full security, the construction should also include the IV in the MAC input (domain separation of all inputs to the MAC), which is standard practice in correct AE constructions.
