# Problem 2B: Three Ways to Compose Encryption and MAC for Authenticated Encryption

## Setting

Let $\Pi_E = (\mathsf{KGen}_E, \mathsf{Enc}, \mathsf{Dec})$ be a symmetric encryption scheme with:

- $\mathsf{KGen}_E$ — key generation, outputs a symmetric key $k_E \in \mathcal{K}_E$.
- $\mathsf{Enc}_{k_E}(n, m)$ — encryption algorithm taking a nonce $n$ and a message $m \in \mathcal{M}$, and outputting a ciphertext $c$.
- $\mathsf{Dec}_{k_E}(n, c)$ — decryption algorithm taking a nonce $n$ and a ciphertext $c$, and outputting a message $m$ or a rejection symbol $\perp$.

Let $\Pi_M = (\mathsf{KGen}_M, \mathsf{Tag}, \mathsf{Vfy})$ be a message authentication code (MAC) scheme with:

- $\mathsf{KGen}_M$ — key generation, outputs a MAC key $k_M \in \mathcal{K}_M$.
- $\mathsf{Tag}_{k_M}(m)$ — tagging algorithm taking a message $m \in \mathcal{M}$, and outputting a tag $\tau$.
- $\mathsf{Vfy}_{k_M}(m, \tau)$ — verification algorithm taking a message $m$ and a tag $\tau$, and outputting a bit $\{\top, \bot\}$.

We assume that for the composition the encryption scheme and the MAC scheme may use the same key or separate keys. Without loss of generality we assume **two separate keys** $(k_E, k_M)$, obtained by running $\mathsf{KGen}_E$ and $\mathsf{KGen}_M$ independently (or by key separation from a single key).

---

## 1. Encrypt-then-MAC (EtM)

### Description

EtM first encrypts the message, then authenticates the resulting ciphertext with a MAC. This is widely regarded as the **correct and simplest** composition.

**Encryption:** $\mathsf{Enc}^{EtM}_{(k_E, k_M)}(n, m)$

1. Compute the ciphertext: $c \gets \mathsf{Enc}_{k_E}(n, m)$.
2. Compute the tag: $\tau \gets \mathsf{Tag}_{k_M}(c)$.
3. Output the pair: $(c, \tau)$.

**Decryption:** $\mathsf{Dec}^{EtM}_{(k_E, k_M)}(n, c, \tau)$

1. First verify the tag: if $\mathsf{Vfy}_{k_M}(c, \tau) \neq \top$, output $\perp$ and abort.
2. If verification passes, decrypt: $m \gets \mathsf{Dec}_{k_E}(n, c)$.
3. Output $m$.

### Key Property

The MAC authenticates the ciphertext *after* encryption. This means the MAC tag protects the ciphertext against any modification. Decryption is only attempted on ciphertexts whose tags verify, which avoids potential decryption-oracle issues. The security proof is clean and modular: IND-CPA of $\Pi_E$ plus strong unforgeability of $\Pi_M$ implies IND-CPA + INT-CTXT of the composition.

---

## 2. MAC-then-Encrypt (MtE)

### Description

MtE first computes a MAC over the plaintext, then encrypts the concatenation of the plaintext and the tag.

**Encryption:** $\mathsf{Enc}^{MtE}_{(k_E, k_M)}(n, m)$

1. Compute the tag: $\tau \gets \mathsf{Tag}_{k_M}(m)$.
2. Compute the ciphertext: $c \gets \mathsf{Enc}_{k_E}(n, m \,\|\, \tau)$.
3. Output $c$ (which encodes both $m$ and $\tau$).

**Decryption:** $\mathsf{Dec}^{MtE}_{(k_E, k_M)}(n, c)$

1. Decrypt: $(m, \tau) \gets \mathsf{Dec}_{k_E}(n, c)$. If decryption returns $\perp$, output $\perp$.
2. Verify the tag: if $\mathsf{Vfy}_{k_M}(m, \tau) \neq \top$, output $\perp$.
3. If verification passes, output $m$.

### Key Property

The MAC is applied to the *plaintext* before encryption, and both the plaintext and the tag are encrypted together. This means the verifier receives the ciphertext, decrypts it to recover $(m, \tau)$, and then checks the tag. **Caveat:** MtE can be insecure if the underlying encryption scheme is malleable (e.g., a stream cipher) because an adversary who modifies the ciphertext $c$ will obtain a modified $(m', \tau')$ after decryption. The tag $\tau'$ will then be checked against the modified $m'$, and if the MAC has any weakness or if the encryption scheme leaks information about the MAC key, forgery may be possible. MtE is known to be secure under certain restricted conditions but is **not** as straightforwardly secure as EtM in the general case.

---

## 3. Encrypt-and-MAC (E&M)

### Description

E&M computes both an encryption of the message and a MAC of the message *independently*, then outputs both.

**Encryption:** $\mathsf{Enc}^{E\&M}_{(k_E, k_M)}(n, m)$

1. Compute the ciphertext: $c \gets \mathsf{Enc}_{k_E}(n, m)$.
2. Compute the tag: $\tau \gets \mathsf{Tag}_{k_M}(m)$.
3. Output the pair: $(c, \tau)$.

**Decryption:** $\mathsf{Dec}^{E\&M}_{(k_E, k_M)}(n, c, \tau)$

1. Verify the tag first: if $\mathsf{Vfy}_{k_M}(m_{\text{from }} c, \tau) \neq \top$, output $\perp$.
2. In practice, the tag is verified after decryption:
   - Decrypt: $m \gets \mathsf{Dec}_{k_E}(n, c)$. If $\perp$, output $\perp$.
   - Verify: if $\mathsf{Vfy}_{k_M}(m, \tau) \neq \top$, output $\perp$.
3. If verification passes, output $m$.

*(Note: Since the tag is computed over the plaintext $m$, the verifier must first decrypt $c$ to obtain $m$ before verifying $\tau$. Some variants compute the tag over the ciphertext, but the standard "encrypt-and-MAC" computes the tag over the plaintext.)*

### Key Property

The MAC and the encryption are computed **independently** and **simultaneously** (in parallel). Both the ciphertext $c$ and the tag $\tau$ are output. Since the tag is computed over the plaintext, the verifier must decrypt first and then verify. This means E&M does **not** provide ciphertext integrity *before* decryption, and an adversary can mount chosen-ciphertext attacks by submitting modified ciphertexts to the decryption oracle before the tag is checked. Moreover, the MAC reveals information about the plaintext (since $\tau = \mathsf{Tag}_{k_M}(m)$ may leak information), which can compromise the IND-CPA security of the encryption. E&M is generally considered **insecure** as a general-purpose AE construction.

---

## 4. Summary Comparison

| Aspect | EtM | MtE | E&M |
|--------|-----|-----|-----|
| What is MAC'd? | Ciphertext $c$ | Plaintext $m$ | Plaintext $m$ |
| Order | Encrypt first, then MAC | MAC first, then Encrypt | Both independently in parallel |
| Tag over | $c$ | $m$ | $m$ |
| Security | Secure (provable) | Conditionally secure | Insecure (information leak + no ciphertext integrity before decrypt) |
| Output format | $(c, \tau)$ | $c$ (containing $m \,\|\, \tau$) | $(c, \tau)$ |

## 5. Key Observations

- **EtM** is provably secure when $\Pi_E$ is IND-CPA and $\Pi_M$ is SUF-CMA (Bellare–Namprempre). It is the recommended composition in practice (used, for example, in IPsec and TLS's Encrypt-then-MAC mode).
- **MtE** can be secure but requires additional assumptions on the encryption scheme (e.g., that it does not malleate in ways that affect the MAC verification).
- **E&M** is vulnerable to information leakage through the MAC and does not provide integrity of the ciphertext prior to decryption, making it unsuitable for general use.

*End of Answer.*
