# Problem 2, Question B — Composing Encryption and MAC for Authenticated Encryption

## Problem Setup

We are given:

- A symmetric encryption scheme $\Sigma_E = (\mathsf{KGen}_E, \mathsf{Enc}, \mathsf{Dec})$, where
  - $\mathsf{KGen}_E(1^\lambda) \to k_E$,
  - $\mathsf{Enc}_{k_E}(m) \to c$,
  - $\mathsf{Dec}_{k_E}(c) \to m \text{ or } \perp$.

- A message authentication code scheme $\Sigma_M = (\mathsf{KGen}_M, \mathsf{Tag}, \mathsf{Vfy})$, where
  - $\mathsf{KGen}_M(1^\lambda) \to k_M$,
  - $\mathsf{Tag}_{k_M}(m) \to t$,
  - $\mathsf{Vfy}_{k_M}(m, t) \to \{0, 1\}$ (accept or reject).

We wish to construct an authenticated encryption (AE) scheme $\mathcal{AE} = (\mathsf{KGen}, \mathsf{Enc}, \mathsf{Dec})$ by composing these two primitives. Three standard composition strategies exist: **Encrypt-then-MAC (EtM)**, **MAC-then-Encrypt (MtE)**, and **Encrypt-and-MAC (E&M)**. Each uses two independent keys $(k_E, k_M)$ generated independently.

---

## 1. Encrypt-then-MAC (EtM)

### Encryption

On input message $m$:

1. Compute the ciphertext $c \leftarrow \mathsf{Enc}_{k_E}(m)$.
2. Compute the MAC tag $t \leftarrow \mathsf{Tag}_{k_M}(c)$ on the ciphertext $c$.
3. Output the authenticated ciphertext $\tau = (c, t)$.

Formally:
$$\mathsf{Enc}_{(k_E, k_M)}(m) \;=\; \bigl(\,\mathsf{Enc}_{k_E}(m),\; \mathsf{Tag}_{k_M}\bigl(\mathsf{Enc}_{k_E}(m)\bigr)\,\bigr).$$

### Decryption

On input authenticated ciphertext $\tau = (c, t)$:

1. First verify the tag: check whether $\mathsf{Vfy}_{k_M}(c, t) = 1$.
2. If verification **fails** ($\mathsf{Vfy}_{k_M}(c, t) = 0$), output $\perp$ and **do not** attempt decryption.
3. If verification **succeeds**, compute $m \leftarrow \mathsf{Dec}_{k_E}(c)$ and output $m$.

Formally:
$$\mathsf{Dec}_{(k_E, k_M)}(c, t) \;=\; \begin{cases}
\mathsf{Dec}_{k_E}(c) & \text{if } \mathsf{Vfy}_{k_M}(c, t) = 1, \\
\perp & \text{otherwise.}
\end{cases}$$

### Security Properties

EtM is the **recommended and provably secure** composition strategy. A foundational result by Bellare and Namprempre (2000) proves that if the underlying encryption scheme is IND-CPA secure and the MAC scheme is EUF-CMA (existentially unforgeable under chosen-message attacks) secure, then the resulting EtM scheme is AE-secure (i.e., IND-CPA + INT-CTXT secure).

The key insight is that the MAC authenticates the ciphertext **before** decryption takes place. Any tampering with the ciphertext is detected by MAC verification, which happens first. This means the decryption oracle never sees malformed ciphertexts, preventing decryption-oracle-based attacks. EtM also naturally yields INT-CTXT security because a valid tag proves that the ciphertext has not been altered.

---

## 2. MAC-then-Encrypt (MtE)

### Encryption

On input message $m$:

1. Compute the MAC tag $t \leftarrow \mathsf{Tag}_{k_M}(m)$ on the plaintext $m$.
2. Concatenate the message with the tag: $m' = m \mathbin\| t$.
3. Compute the ciphertext $c \leftarrow \mathsf{Enc}_{k_E}(m \mathbin\| t)$.
4. Output the ciphertext $c$.

Formally:
$$\mathsf{Enc}_{(k_E, k_M)}(m) \;=\; \mathsf{Enc}_{k_E}\Bigl(m \mathbin\| \mathsf{Tag}_{k_M}(m)\Bigr).$$

### Decryption

On input ciphertext $c$:

1. First decrypt to obtain the candidate plaintext and tag: $(m', t') \leftarrow \mathsf{Dec}_{k_E}(c)$.
2. Then verify the tag: check whether $\mathsf{Vfy}_{k_M}(m', t') = 1$.
3. If verification **succeeds**, output $m'$.
4. If verification **fails**, output $\perp$.

Formally:
$$\mathsf{Dec}_{(k_E, k_M)}(c) \;=\; \begin{cases}
m' & \text{if } (m', t') = \mathsf{Dec}_{k_E}(c) \text{ and } \mathsf{Vfy}_{k_M}(m', t') = 1, \\
\perp & \text{otherwise.}
\end{cases}$$

### Security Properties

MtE is **problematic in general**. The main issue is that decryption is performed *before* MAC verification. An adversary can submit a malformed ciphertext $c$ to the decryption oracle, which will attempt to decrypt it before checking whether the (hidden) tag is valid. If the encryption scheme uses a padding-based cipher (e.g., AES in CBC mode with PKCS#7 padding), this can lead to **padding oracle attacks**: the decryption routine may produce distinguishable error messages (padding error vs. MAC error) depending on the structure of the decrypted plaintext, leaking information about the plaintext one bit at a time.

MtE is provably secure only under additional assumptions (e.g., if the encryption scheme is a secure authenticated channel or a randomized stream cipher with appropriate properties). In the general case, MtE does **not** guarantee IND-CPA + INT-CTXT security. Notably, MtE is not known to be secure under the standard IND-CPA + EUF-CMA assumptions alone.

> **Remark:** Despite this theoretical weakness, MtE was used in protocols such as IPsec ESP and TLS 1.0/1.1. In practice, these protocols mitigated the risk by always computing the MAC over the ciphertext *and* including a header (e.g., length), and by ensuring that decryption errors always produce the same error response regardless of the underlying cause.

---

## 3. Encrypt-and-MAC (E&M)

### Encryption

On input message $m$:

1. Independently compute the ciphertext $c \leftarrow \mathsf{Enc}_{k_E}(m)$.
2. Independently compute the MAC tag $t \leftarrow \mathsf{Tag}_{k_M}(m)$ on the plaintext $m$.
3. Output the pair $\tau = (c, t)$.

Formally:
$$\mathsf{Enc}_{(k_E, k_M)}(m) \;=\; \bigl(\,\mathsf{Enc}_{k_E}(m),\; \mathsf{Tag}_{k_M}(m)\,\bigr).$$

### Decryption

On input authenticated ciphertext $\tau = (c, t)$:

1. First decrypt to recover the candidate plaintext: $m' \leftarrow \mathsf{Dec}_{k_E}(c)$.
2. Then verify the tag: check whether $\mathsf{Vfy}_{k_M}(m', t) = 1$.
3. If verification **succeeds**, output $m'$.
4. If verification **fails**, output $\perp$.

Formally:
$$\mathsf{Dec}_{(k_E, k_M)}(c, t) \;=\; \begin{cases}
m' & \text{if } m' = \mathsf{Dec}_{k_E}(c) \text{ and } \mathsf{Vfy}_{k_M}(m', t) = 1, \\
\perp & \text{otherwise.}
\end{cases}$$

### Security Properties

E&M is also **problematic in general**. The primary issue is that both the encryption and the MAC operate on the *plaintext* independently. This creates several vulnerabilities:

- **Plaintext information leakage via the MAC tag:** Since the tag $t$ is computed on the plaintext $m$, and the tag itself is part of the transmitted ciphertext, an adversary may learn information about $m$ from observing $t$ — even without being able to decrypt $c$. If the MAC is not a pseudorandom function (PRF), the tag may leak bits of the plaintext. Even with a PRF-based MAC, the tag reveals that the ciphertext is authentic, which may not be desired.

- **No protection of the ciphertext by encryption:** The encryption does not "cover" the MAC, so an adversary can alter $c$ without affecting $t$. The decryption will attempt to decrypt the altered ciphertext and then check whether the (possibly unrelated) tag matches the decrypted plaintext — which will almost certainly fail. This makes E&M susceptible to message replacement attacks and does not provide strong integrity guarantees.

- **No IND-CPA security:** E&M fails to achieve IND-CPA security in general. The MAC tag $t = \mathsf{Tag}_{k_M}(m)$ may allow an adversary to distinguish encryptions of two chosen plaintexts, since the tag may correlate with the plaintext in a way that breaks indistinguishability.

E&M can be proven secure under stronger assumptions (e.g., if the MAC is a secure PRF and the encryption scheme is secure against known-plaintext attacks), but it is **not** AE-secure under the standard IND-CPA + EUF-CMA assumptions alone.

---

## Comparison Summary

| Aspect | EtM (Encrypt-then-MAC) | MtE (MAC-then-Encrypt) | E&M (Encrypt-and-MAC) |
|---|---|---|---|
| **What the MAC covers** | Ciphertext $c$ | Plaintext $m$ | Plaintext $m$ |
| **Order of operations** | Encrypt, then MAC the result | MAC the plaintext, then encrypt both | Encrypt and MAC plaintext independently |
| **Verification before decryption** | Yes (MAC verified on $c$ before $\mathsf{Dec}$) | No (decrypt first, then verify MAC) | No (decrypt first, then verify MAC) |
| **Proven AE-secure (IND-CPA + EUF-CMA)** | Yes | No (requires extra assumptions) | No (requires extra assumptions) |
| **Padding oracle risk** | None | Possible (decryption before verification) | Possible (decryption before verification) |
| **MAC tag leaks plaintext?** | No (tag is on ciphertext) | No (tag is encrypted) | Yes (tag is on plaintext, sent in clear) |
| **Protocol usage** | TLS 1.3, SSH (recommended) | IPsec ESP, TLS 1.0/1.1 | Rarely used in practice |

### Intuition

- **EtM** is the "right" way to compose encryption and MAC because the MAC authenticates what is actually being transmitted (the ciphertext), and verification occurs before decryption — so the decryption oracle is never exposed to malformed inputs.

- **MtE** is fragile because the decryption is performed before verification, potentially leaking information through decryption errors.

- **E&M** is insecure because the MAC tag itself is computed on the plaintext and transmitted in the clear, which can leak information about the message.
