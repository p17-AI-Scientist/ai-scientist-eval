# Problem 2, Question F — Using a KDF to Fix the EtM Key Separation Problem

## 1. The Problem

In the EtM construction from Question E, the **same key** $k$ was used for both CBC-encryption and CBC-MAC. This caused two failures:

- **Confidentiality failure:** The CBC-MAC tag leaked information about the plaintext because the block-cipher evaluation $E_k$ appeared in both the encryption and MAC computations, enabling the attacker to cancel out the random IV.
- **Integrity failure:** The CBC-MAC intermediate state collided across different messages because the block-cipher evaluation $E_k$ appeared in both contexts.

Both failures stem from the same root cause: **the key $k$ is shared between two cryptographic primitives that both use $E_k$, creating algebraic relationships between them.**

## 2. The Fix: Key Derivation Function (KDF)

A **Key Derivation Function (KDF)** takes a single master key (or master secret) $K$ and deterministically derives multiple independent sub-keys for the individual components. We define:

$$
(k_E, k_M) \;=\; \mathsf{KDF}(K, \textsf{info}) \;=\; \bigl(\;\mathsf{KDF}_E(K, \textsf{info}_E),\;\; \mathsf{KDF}_M(K, \textsf{info}_M)\;\bigr)
$$

where:
- $K \xleftarrow{\$} \{0, 1\}^\lambda$ is the master key.
- $\mathsf{KDF}$ is a domain-separated key derivation function (e.g., based on HKDF, HMAC-based KDF, or a counter-based construction).
- $\textsf{info}_E \neq \textsf{info}_M$ are distinct domain separation labels, e.g., $\textsf{info}_E = \text{"ENCRYPT"}$ and $\textsf{info}_M = \text{"MAC"}$.
- $k_E = \mathsf{KDF}_E(K, \textsf{info}_E)$ is the encryption sub-key.
- $k_M = \mathsf{KDF}_M(K, \textsf{info}_M)$ is the MAC sub-key.

## 3. Revised EtM Construction with KDF-Derived Keys

The revised EtM composition $\Pi_{\text{EtM-KDF}} = (\mathsf{KGen}, \mathsf{Enc}, \mathsf{Dec})$ is:

**Key generation:**
$$\mathsf{KGen}(1^\lambda):\quad K \xleftarrow{\$} \{0,1\}^\lambda;\quad (k_E, k_M) \xleftarrow{\$} \mathsf{KDF}(K, \textsf{"EtM"});\quad \text{output } (k_E, k_M)$$

**Encryption** $\mathsf{Enc}_{(k_E, k_M)}(m)$:
1. $C \leftarrow \mathsf{Enc}_{k_E}^{\text{CBC}}(m)$  — CBC-encryption with key $k_E$.
2. $\tau \leftarrow \mathsf{Tag}_{k_M}^{\text{CBC-MAC}}(C)$  — CBC-MAC with key $k_M$.
3. Output $(C, \tau)$.

**Decryption** $\mathsf{Dec}_{(k_E, k_M)}(C, \tau)$:
1. If $\mathsf{Vfy}_{k_M}^{\text{CBC-MAC}}(C, \tau) = 0$, output $\perp$.
2. Otherwise, output $\mathsf{Dec}_{k_E}^{\text{CBC}}(C)$.

## 4. Why the KDF Fixes Both Attacks

### 4.1 Confidentiality — The IV-Cancellation Attack is Neutralized

In the original attack, the adversary relied on the fact that the CBC-MAC tag for message $0^n$ was:

$$\tau = E_k\bigl(E_k(r) \oplus E_k(r)\bigr) = E_k(0^n)$$

where the same $k$ made $E_k(r)$ appear in both positions, enabling the XOR cancellation.

With the KDF-derived keys, the encryption uses $E_{k_E}$ and the MAC uses $E_{k_M}$ where $k_E \neq k_M$. Now the CBC-MAC tag is:

$$\tau = E_{k_M}\Bigl(E_{k_M}(r) \oplus E_{k_E}(r)\Bigr)$$

**There is no XOR cancellation here**, because $E_{k_M}(r) \neq E_{k_E}(r)$. The two terms come from different block ciphers (different keys), so they are pseudorandom and independent. The tag for message $0^n$ is now a pseudorandom value that depends on the IV $r$, providing no constant fingerprint that the adversary can learn in advance.

More precisely, since $k_E$ and $k_M$ are derived by a secure KDF from a fresh master key $K$, they are computationally indistinguishable from two independent uniform keys. The adversary cannot relate $E_{k_E}(r)$ to $E_{k_M}(r)$, so the tag provides no information about the plaintext.

**Result:** The IND-CPA attack collapses; the advantage of any efficient adversary is bounded by the KDF's pseudorandomness advantage and the IND-CPA security of CBC-encryption with key $k_E$, both of which are negligible.

### 4.2 Integrity — The Stitching Attack is Neutralized

In the original attack, the adversary exploited the fact that two different oracle queries produced ciphertexts whose first two CBC-MAC blocks shared the same intermediate state:

$$u_2 = E_k(E_k(r_1) \oplus c_{1,1}) = E_k(E_k(r_1) \oplus E_k(r_1)) = E_k(0^n)$$

$$u_2 = E_k(E_k(r_2) \oplus c_{2,1}) = E_k(E_k(r_2) \oplus E_k(r_2)) = E_k(0^n)$$

With the KDF-derived keys:

$$u_2 = E_{k_M}\bigl(E_{k_M}(r) \oplus E_{k_E}(r)\bigr)$$

This value is now **random** (under the assumption that $E_{k_E}$ and $E_{k_M}$ are independent PRPs) and **different for each random IV**. There is no fixed intermediate state that all messages of the form $(0^n, \alpha)$ share.

Specifically, for two oracle queries with IVs $r_1$ and $r_2$:

$$u_2^{(1)} = E_{k_M}\bigl(E_{k_M}(r_1) \oplus E_{k_E}(r_1)\bigr) \neq E_{k_M}\bigl(E_{k_M}(r_2) \oplus E_{k_E}(r_2)\bigr) = u_2^{(2)}$$

with overwhelming probability, because $r_1 \neq r_2$ and $E_{k_M}$ and $E_{k_E}$ are independent PRPs. The adversary can no longer stitch blocks from two different responses into a valid ciphertext, because the MAC tag was computed under a different intermediate state.

**Result:** The INT-CTXT attack collapses; any forgery would require forging a CBC-MAC tag under key $k_M$, which is EUF-CMA secure by assumption. The adversary's advantage is bounded by $\mathsf{Adv}^{\mathsf{euf\text{-}cma}}_{\text{CBC-MAC}}(\mathcal{A}')$, which is negligible.

## 5. Security Guarantee

The KDF approach ensures **key separation**: the encryption and MAC operations use keys that are computationally indistinguishable from independent uniform keys. The formal guarantee is:

- If $K$ is uniform and $\mathsf{KDF}$ is a secure pseudorandom function (or family), then $(k_E, k_M)$ is computationally indistinguishable from two independent uniform keys $(k_E^*, k_M^*)$.
- Under independent keys, CBC-encryption with $k_E$ provides IND-CPA security.
- Under independent keys, CBC-MAC with $k_M$ provides EUF-CMA security (for fixed-length messages).
- The EtM composition of two independently keyed primitives is generically AE-secure (as proven in Question D).

Thus, by using a KDF to derive independent sub-keys from a single master key, we recover the full AE security of the EtM construction while maintaining the convenience of managing a single key.
