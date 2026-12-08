

# Question B: Generic Composition for Authenticated Encryption

Given a symmetric encryption scheme $\Pi_E = (KGen_E, Enc, Dec)$ and a MAC scheme $\Pi_M = (KGen_M, Tag, Vfy)$, we can construct an Authenticated Encryption (AE) scheme $\Pi_{AE} = (Gen, Enc_{AE}, Dec_{AE})$ using the following three generic compositions. In all cases, key generation independently samples $k_E \leftarrow KGen_E$ and $k_M \leftarrow KGen_M$, and the combined key is $(k_E, k_M)$.

## 1. Encrypt-then-MAC (EtM)

In EtM, the message is encrypted first, and a MAC is then computed over the resulting ciphertext. During decryption, the MAC is verified before the ciphertext is passed to the decryption algorithm. This is widely regarded as the most robust and modular composition.

- **Encryption:** $\text{Enc}_{AE}((k_E, k_M), m)$:
  1. Compute $c \leftarrow Enc(k_E, m)$.
  2. Compute $t \leftarrow Tag(k_M, c)$.
  3. Return the ciphertext $(c, t)$.

- **Decryption:** $\text{Dec}_{AE}((k_E, k_M), (c, t))$:
  1. Verify the MAC: if $Vfy(k_M, c, t) \neq 1$, return $\perp$.
  2. If verification passes, compute $m \leftarrow Dec(k_E, c)$.
  3. Return $m$.

## 2. MAC-then-Encrypt (MtE)

In MtE, a MAC is computed over the plaintext message, and then the concatenation of the message and the MAC tag is encrypted. The MAC tag is hidden inside the encryption scheme and is not explicitly output as a separate component.

- **Encryption:** $\text{Enc}_{AE}((k_E, k_M), m)$:
  1. Compute $t \leftarrow Tag(k_M, m)$.
  2. Compute $c \leftarrow Enc(k_E, m \| t)$ (where $\|$ denotes concatenation, typically with a delimiter or fixed-length encoding to allow unambiguous splitting during decryption).
  3. Return the ciphertext $c$.

- **Decryption:** $\text{Dec}_{AE}((k_E, k_M), c)$:
  1. Compute $(m, t) \leftarrow Dec(k_E, c)$. If the decryption algorithm outputs $\perp$, return $\perp$.
  2. Verify the MAC: if $Vfy(k_M, m, t) \neq 1$, return $\perp$.
  3. If verification passes, return $m$.

## 3. Encrypt-and-MAC (E&M)

In E&M, both the encryption and the MAC are computed independently over the plaintext message. The final ciphertext consists of both the encrypted message and the MAC tag. Both components are computed on the plaintext directly.

- **Encryption:** $\text{Enc}_{AE}((k_E, k_M), m)$:
  1. Compute $c \leftarrow Enc(k_E, m)$.
  2. Compute $t \leftarrow Tag(k_M, m)$.
  3. Return the ciphertext $(c, t)$.

- **Decryption:** $\text{Dec}_{AE}((k_E, k_M), (c, t))$:
  1. Compute $m \leftarrow Dec(k_E, c)$. If $m = \perp$, return $\perp$.
  2. Verify the MAC: if $Vfy(k_M, m, t) \neq 1$, return $\perp$.
  3. If verification passes, return $m$.