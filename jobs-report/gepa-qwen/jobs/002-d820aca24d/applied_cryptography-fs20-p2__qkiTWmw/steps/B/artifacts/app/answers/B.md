# Problem 2, Question B — Generic Composition of Encryption and MAC: EtM, MtE, and E&M

## 1. Setup and Ingredients

We are given two primitives:

### Encryption scheme $\Pi_E = (\text{KGen}_E, \text{Enc}, \text{Dec})$

- $\text{KGen}_E(1^\lambda) \to k_E$: generates a symmetric encryption key.
- $\text{Enc}_{k_E}(m) \to c$: encrypts a message $m \in \{0,1\}^*$ to a ciphertext $c$.
- $\text{Dec}_{k_E}(c) \to m$ or $\bot$: decrypts $c$ and returns $m$ or $\bot$ on failure.

### MAC scheme $\Pi_M = (\text{KGen}_M, \text{Tag}, \text{Vfy})$

- $\text{KGen}_M(1^\lambda) \to k_M$: generates a MAC key.
- $\text{Tag}_{k_M}(x) \to \tau$: authenticates a message $x \in \{0,1\}^*$, producing a tag $\tau$.
- $\text{Vfy}_{k_M}(x, \tau) \to \{0,1\}$: returns $1$ if the tag is valid for $x$, and $0$ otherwise.

### Combined key generation

Each composition defines its own key-generation algorithm for the resulting AE scheme $\Sigma = (\text{KGen}, \text{Enc}, \text{Dec})$. We use independent keys $(k_E, k_M)$ drawn independently:

\[
\text{KGen}(1^\lambda) \;\text{outputs}\; (k_E, k_M) \quad \text{where} \quad k_E \leftarrow \text{KGen}_E(1^\lambda),\;\; k_M \leftarrow \text{KGen}_M(1^\lambda).
\]

We now describe the three composition modes.

---

## 2. Encrypt-then-MAC (EtM)

### 2.1 Construction

**Encryption:**
\[
\text{Enc}_{(k_E, k_M)}(m) \;=\; (c, \tau) \quad \text{where}\quad c \leftarrow \text{Enc}_{k_E}(m), \quad \tau \leftarrow \text{Tag}_{k_M}(c).
\]

The MAC tag is computed **over the ciphertext** $c$ only. The output is the concatenation $(c, \tau)$.

**Decryption:**
\[
\text{Dec}_{(k_E, k_M)}(c, \tau) \;=\;
\begin{cases}
\text{Dec}_{k_E}(c) & \text{if } \text{Vfy}_{k_M}(c, \tau) = 1 \\
\bot & \text{otherwise}
\end{cases}
\]

The integrity check is performed **first**: the MAC is verified on $c$ before any decryption is attempted. Only if verification succeeds is decryption carried out.

### 2.2 Security properties

EtM is provably AE-secure (simultaneously IND-CPA and INT-CTXT) under the assumptions that:
- $\Pi_E$ is IND-CPA secure, and
- $\Pi_M$ is INT-CTXT (strong unforgeable) secure.

This is because the MAC authenticates the ciphertext directly, preventing any tampering, and IND-CPA of the encryption protects the plaintext's confidentiality independently.

---

## 3. MAC-then-Encrypt (MtE)

### 3.1 Construction

**Encryption:**
\[
\text{Enc}_{(k_E, k_M)}(m) \;=\; c \quad \text{where}\quad c \leftarrow \text{Enc}_{k_E}\bigl(m \,\|\, \text{Tag}_{k_M}(m)\bigr).
\]

The MAC tag is computed **over the plaintext** $m$, then the concatenation $(m, \tau)$ is encrypted as a whole. The ciphertext is the single encrypted block $c$.

**Decryption:**
\[
\text{Dec}_{(k_E, k_M)}(c) \;=\;
\begin{cases}
m & \text{if } m = (m', \tau),\;\; \text{Vfy}_{k_M}(m', \tau) = 1,\;\; \text{and } m' \in \{0,1\}^* \\
\bot & \text{otherwise}
\end{cases}
\]

First decrypt to recover $m \,\|\, \tau$, then verify the MAC on the extracted $m$. If verification succeeds, output $m$; otherwise output $\bot$.

### 3.2 Security properties

MtE is generally **not** provably AE-secure under all circumstances:

- MtE can achieve IND-CPA if the encryption scheme provides some padding or format (i.e., the padded encryption output is distinguishable from random), but this requires additional assumptions.
- MtE can fail to provide INT-CTXT security when the encryption scheme is malleable, since an adversary who cannot read the ciphertext can still manipulate it and the decryption/verification step may produce an informative response (ciphertext-malleability attacks).
- Certain encryption schemes (e.g., those using a stream cipher or OTP) have been shown to be vulnerable to forgery under MtE, because the attacker can modify the ciphertext and observe whether decryption produces a valid or invalid tag.

Thus, MtE is the **least** reliable of the three compositions and is not recommended when strong AE security is required.

---

## 4. Encrypt-and-MAC (E&M)

### 4.1 Construction

**Encryption:**
\[
\text{Enc}_{(k_E, k_M)}(m) \;=\; (c, \tau) \quad \text{where}\quad c \leftarrow \text{Enc}_{k_E}(m), \quad \tau \leftarrow \text{Tag}_{k_M}(m).
\]

Both the ciphertext $c$ and the MAC tag $\tau$ are computed **independently and in parallel** from the same plaintext $m$. The output is the pair $(c, \tau)$.

**Decryption:**
\[
\text{Dec}_{(k_E, k_M)}(c, \tau) \;=\;
\begin{cases}
\text{Dec}_{k_E}(c) & \text{if } \text{Vfy}_{k_M}(\text{Dec}_{k_E}(c), \tau) = 1 \\
\bot & \text{otherwise}
\end{cases}
\]

The tag is verified on the **decrypted plaintext**. The MAC authenticates the plaintext $m$ after decryption, not the ciphertext.

### 4.2 Security properties

E&M is AE-secure under **stronger** conditions than EtM:

- IND-CPA is achieved if $\Pi_E$ is IND-CPA secure and the MAC is pseudorandom (i.e., $\text{Tag}_{k_M}(m)$ is computationally indistinguishable from random, for random $m$).
- INT-CTXT is achieved if $\Pi_M$ is INT-CTXT secure and $\Pi_E$ is a pseudorandom permutation (PRP) or provides adequate randomness.
- However, E&M can leak information about the plaintext because the MAC tag is computed on the plaintext and is sent in the clear alongside the ciphertext.

In general, E&M is secure but requires more careful analysis and stronger assumptions on both the encryption and the MAC compared to EtM.

---

## 5. Summary Comparison Table

| Mode | MAC computed on | Tag output alongside | Decryption order | AE security (under IND-CPA + INT-CTXT) |
|------|----------------|----------------------|-------------------|----------------------------------------|
| **EtM** | Ciphertext $c$ | $(c, \tau)$ | Verify MAC first, then decrypt | Provably secure (Bellare–Namprempre) |
| **MtE** | Plaintext $m$ | Single ciphertext $c$ (contains encrypted $m\|\tau$) | Decrypt first, then verify MAC | Not always secure; malleability risk |
| **E&M** | Plaintext $m$ | $(c, \tau)$ | Decrypt first, then verify MAC on plaintext | Secure under stronger assumptions |

---

## 6. Key Takeaway

Among the three generic compositions, **Encrypt-then-MAC (EtM)** is the only mode that achieves both IND-CPA and INT-CTXT security simultaneously under the standard assumptions that the encryption scheme is IND-CPA secure and the MAC is INT-CTXT secure. This is the mode recommended in both theory and practice (e.g., TLS 1.3 uses a construction inspired by EtM, and RFC 5116 for AEAD defines an analogous approach).

---

## References

1. M. Bellare and C. Namprempre, "Authenticated Encryption: Relations among notions and analysis of the generic composition paradigm," *Lecture Notes in Computer Science*, vol. 1833, pp. 531–545, 2000.
2. D. Boneh and V. Shoup, *A Graduate Course in Applied Cryptography*, 2024.
3. V. Shoup, "On formal models for secure key exchange (Version 3)," *IACR Cryptology ePrint Archive*, 2002.
