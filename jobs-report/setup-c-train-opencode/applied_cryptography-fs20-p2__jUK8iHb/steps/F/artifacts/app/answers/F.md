# Problem 2, Question F — Using a KDF to Fix the EtM Key-Sharing Issue

## The Problem (Recap)

In Question E, the EtM construction using CBC-Enc and CBC-MAC failed because the **same key** $k$ was used for both components. This broke both IND-CPA confidentiality and INT-CTXT integrity, because:

- The algebraic structure of CBC-Enc (ciphertext block $c = m \oplus iv$) combined with CBC-MAC's computation on the ciphertext ($t = E_k(E_k(iv) \oplus c)$) under the shared key $k$ created exploitable relations.
- The confidentiality attack worked because the ciphertext structure $(iv, m \oplus iv)$ with shared-key CBC-MAC revealed information about the plaintext.
- The integrity attack worked because the adversary could use the public block cipher $E_k$ to derive valid tags for fresh ciphertexts from observed encryptions.

## The Fix: Key Derivation

A **Key Derivation Function (KDF)** takes a single master key (or shared secret) $k_{\text{master}} \in \{0, 1\}^n$ and derives two independent subkeys:

$$
(k_E, k_M) \leftarrow \mathsf{KDF}(k_{\text{master}}, \mathsf{label}),
$$

where the **label** ensures that $k_E$ and $k_M$ are cryptographically independent even though they originate from the same master key.

### Concrete Construction

A simple and standard construction uses a hash-based KDF with domain separation:

$$
k_E \leftarrow H(k_{\text{master}} \,\|\, 0 \,\|\, \ell), \qquad
k_M \leftarrow H(k_{\text{master}} \,\|\, 1 \,\|\, \ell),
$$

where $H$ is a cryptographic hash function (e.g., SHA-256), $\ell$ is the output length in bits, and the prefixes `0` and `1` provide **domain separation**. The value `0` signals that the derived key is for encryption, and `1` signals that it is for MAC.

Alternatively, using HMAC-based KDF (HKDF):

$$
(k_E, k_M) \leftarrow \mathsf{HKDF}(k_{\text{master}}, \mathsf{info}_E \parallel \mathsf{info}_M),
$$

where $\mathsf{info}_E = \text{"CBC-Enc"}$ and $\mathsf{info}_M = \text{"CBC-MAC"}$. HKDF will expand and extract to produce two uniformly random, independent keys.

### Why This Works

With separate keys $k_E$ and $k_M$:

1. **The confidentiality attack fails.** When $m = 0^\ell$, we still have $c = iv$, so the ciphertext blocks are equal. However, this is a property of the simplified CBC-Enc scheme itself, not of the key sharing. More importantly, the **integrity attack** fundamentally breaks because the tag for the new ciphertext now requires computing $E_{k_M}$, but the adversary only knows $k_E$ (if they could compute it) — they have no access to $k_M$ at all. The tag $t = E_{k_M}(E_{k_M}(iv) \oplus c)$ no longer has any algebraic relation to any value derivable using $k_E$ or the block cipher structure known to the adversary.

2. **The proof from Question D applies.** With independent keys, the reductions work:
   - For IND-CPA: the reduction generates $k_M$ independently and tags challenge ciphertexts with its own MAC key.
   - For INT-CTXT: the reduction generates $k_E$ independently and produces valid ciphertexts to query its MAC oracle.

3. **Domain separation prevents cross-compounding.** Even if $E_{k_E}$ and $E_{k_M}$ share the same underlying algorithm (e.g., AES), the keys are independent, so outputs of $E_{k_E}$ are pseudorandom and independent of outputs of $E_{k_M}$.

### Formal Justification

If $H$ is a secure random oracle (or if $H$ is a secure PRF and we apply it as a KDF), then for any efficient adversary $\mathcal{A}$, the derived keys $(k_E, k_M)$ are computationally indistinguishable from two independent uniform keys. Therefore, replacing the shared key $k$ with $(k_E, k_M)$ derived via a secure KDF reduces the attack advantage to zero (negligible), because the attacks from Question E relied on the adversary being able to compute both $E_k(iv)$ and $E_k(E_k(iv) \oplus c)$ — which is no longer possible when the encryption and MAC use different keys.

The KDF approach thus **restores the conditions** under which the generic EtM composition theorem (Question D) holds.
