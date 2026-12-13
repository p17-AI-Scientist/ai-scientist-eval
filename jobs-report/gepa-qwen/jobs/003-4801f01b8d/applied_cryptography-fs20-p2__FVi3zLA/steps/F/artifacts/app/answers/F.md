# Problem 2F: Using a Key Derivation Function to Address Same-Key Issues

## The Problem

In the EtM example from Problem 2E, the same key $k$ was used for both CBC-encryption and CBC-MAC, causing $c = t = E_k(m)$. This made the construction deterministic and allowed both IND-CPA and INT-CTXT attacks. The root cause was that the encryption and MAC computations shared the same key, creating structural dependencies between the ciphertext and the tag.

## Solution: Key Derivation Function

A **Key Derivation Function (KDF)** takes a master key $K$ and derives independent subkeys for each component of the EtM construction. Given a master key $K \in \{0,1\}^{k_{\text{master}}}$, we compute:

$$k_E = \text{KDF}(K, \text{"encryption"})$$
$$k_M = \text{KDF}(K, \text{"MAC"})$$

where the distinct context strings (also called "domain separation labels" or "info" parameters) ensure that $k_E \neq k_M$ and that $k_E$ and $k_M$ are computationally independent.

### Concrete Construction

Let $\text{HMAC-SHA256}$ be used as the KDF (a common and well-studied choice):

$$k_E = \text{HMAC-SHA256}(K, \text{"encryption"})$$
$$k_M = \text{HMAC-SHA256}(K, \text{"MAC"})$$

The modified EtM construction then uses:

- **Key Generation**: Choose master key $K \xleftarrow{\$} \{0,1\}^{256}$. Compute $k_E = \text{KDF}(K, \text{"encryption"})$ and $k_M = \text{KDF}(K, \text{"MAC"})$.
- **Encryption**: $c = E_{k_E}(m \oplus IV)$, $t = \text{CBC-MAC}_{k_M}(m, IV)$, output $(c, t)$.
- **Decryption**: Verify $\text{Vfy}_{k_M}(c, t) = 1$, then decrypt $m = E_{k_E}^{-1}(c)$.

### Why This Works

1. **Key independence**: Since a good KDF behaves like a random oracle (or at least a pseudorandom function), the outputs $k_E$ and $k_M$ are computationally indistinguishable from independent random keys. No efficient adversary can relate $k_E$ to $k_M$ without knowing $K$.

2. **Elimination of $c = t$**: With different keys, $c = E_{k_E}(m \oplus IV) \neq E_{k_M}(m \oplus IV) = t$ in general. The ciphertext and tag are computed under independent keys, breaking the structural identity that caused both attacks.

3. **IND-CPA security restored**: The tag $t$ is now computed under key $k_M$, which is independent of $k_E$ used for encryption. Knowing $t$ reveals no information about $m$ to an adversary who does not know $k_M$. The attack from Problem 2E — comparing $t^*$ with $t_0$ to distinguish $m_0$ from $m_1$ — fails because $t_0 = E_{k_M}(m_0)$ and $t^* = E_{k_M}(m_b)$ are independent of $k_E$ and do not allow the adversary to link the challenge to the query.

4. **INT-CTXT security restored**: The iterative forgery attack — computing $(E_{k_E}^{(i+2)}(m), E_{k_E}^{(i+2)}(m))$ — fails because the tag is computed with $k_M$, not $k_E$. The adversary cannot compute valid tags under $k_M$ without knowing $k_M$, and the MAC computation no longer shares the same function instance as the encryption.

### Formal Security Argument

By construction, $(k_E, k_M)$ are jointly pseudorandom if $K$ is uniform and the KDF is a PRF. An adversary $\mathcal{A}$ against the AE security of the derived-key EtM construction can be reduced to:
- an adversary $\mathcal{A}_E$ against IND-CPA of $\Pi_E$ under key $k_E$, and
- an adversary $\mathcal{A}_M$ against SUF-CMA of $\Pi_M$ under key $k_M$,
- an adversary $\mathcal{A}_{\text{KDF}}$ against the pseudorandomness of the KDF.

The advantage bound is:

$$\text{Adv}_{\text{EtM}}^{\text{ae}}(\mathcal{A}) \leq \text{Adv}_{\Pi_E}^{\text{ind-cpa}}(\mathcal{A}_E) + \text{Adv}_{\Pi_M}^{\text{suf-cma}}(\mathcal{A}_M) + \text{Adv}_{\text{KDF}}^{\text{prf}}(\mathcal{A}_{\text{KDF}})$$

Since each term is negligible (assuming secure underlying primitives and a secure KDF), the composition is AE-secure.

### Practical Note

Using a KDF (or a simple XOR with a domain-separation constant, such as $k_M = k_E \oplus \text{const}$) is the standard and recommended practice in all modern AE constructions. For example, NIST SP 800-108 specifies several KDF modes, and protocols like TLS derive separate keys for encryption and MAC via a key derivation function.

---

### Reference

- M. Bellare and C. Namprempre, "Authenticated Encryption: Relations among Notions and Analysis of the Generic Composition Paradigm," *Lecture Notes in Computer Science*, vol. 1880, pp. 571–587, Springer, 2000.
- NIST SP 800-108, "Recommendation for Key Derivation Using Pseudorandom Functions."
