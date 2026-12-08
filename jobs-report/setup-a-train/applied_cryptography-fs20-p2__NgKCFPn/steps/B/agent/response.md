

# Question B: Generic Compositions for Authenticated Encryption

Let the symmetric encryption scheme be $\Pi_E = (\text{KGen}_E, \text{Enc}, \text{Dec})$ and the MAC scheme be $\Pi_M = (\text{KGen}_M, \text{Tag}, \text{Vfy})$. The composed Authenticated Encryption (AE) scheme $\Pi_{AE}$ generates two independent keys: $(K_E, K_M) \leftarrow (\text{KGen}_E, \text{KGen}_M)(1^\lambda)$, and the composite key is $K = (K_E, K_M)$. 

The three standard generic compositions are defined algorithmically as follows:

## 1. Encrypt-then-MAC (EtM)
In this composition, the encryption is applied first, and the MAC is computed over the resulting ciphertext. This is the most widely recommended composition.

**Encryption Algorithm** $\text{AE.Enc}_K(m)$:
1. Compute the ciphertext $c \leftarrow \text{Enc}_{K_E}(m)$.
2. Compute the authentication tag $t \leftarrow \text{Tag}_{K_M}(c)$.
3. Output the composite ciphertext $C \leftarrow (c, t)$.

**Decryption Algorithm** $\text{AE.Dec}_K(C)$:
1. Parse $C$ as $(c, t)$.
2. Verify the tag by computing $b \leftarrow \text{Vfy}_{K_M}(c, t)$.
3. If $b = \text{fail}$, return $\bot$.
4. Otherwise, recover the plaintext $m \leftarrow \text{Dec}_{K_E}(c)$ and return $m$.

*Rigorous Reasoning:* EtM provides a clean separation of concerns. Because the MAC covers the ciphertext, any modification to $c$ will be detected before decryption. If $\text{Enc}$ is IND-CPA secure and $\text{Tag}/\text{Vfy}$ is INT-CTXT secure, EtM is provably secure as a generic construction. It also inherently prevents padding oracle attacks since invalid tags are rejected before the decryption algorithm is invoked.

## 2. MAC-then-Encrypt (MtE)
In this composition, the MAC is computed over the plaintext, and the concatenation of the plaintext and tag is encrypted.

**Encryption Algorithm** $\text{AE.Enc}_K(m)$:
1. Compute the authentication tag $t \leftarrow \text{Tag}_{K_M}(m)$.
2. Form the padded/concatenated message $m' \leftarrow m \| t$.
3. Encrypt the pair $c \leftarrow \text{Enc}_{K_E}(m')$.
4. Output $c$.

**Decryption Algorithm** $\text{AE.Dec}_K(c)$:
1. Decrypt to recover the pair $(m, t) \leftarrow \text{Dec}_{K_E}(c)$.
2. Verify the tag by computing $b \leftarrow \text{Vfy}_{K_M}(m, t)$.
3. If $b = \text{fail}$, return $\bot$.
4. Otherwise, return $m$.

*Rigorous Reasoning:* MtE can be vulnerable if the encryption scheme is malleable. An adversary could alter $c$ to produce a modified ciphertext $c^*$ that decrypts to a valid-looking $(m^*, t^*)$ where $t^*$ is a truncated or modified version of the original tag. If the decryption algorithm does not strictly validate formatting or lengths prior to MAC verification, this can lead to integrity breaches. MtE is generally secure only when $\text{Enc}$ is CCA-secure or when specific structural constraints are met (e.g., $\text{Enc}$ is a stream cipher and $t$ is appended with a delimiter).

## 3. Encrypt-and-MAC (E&M)
In this composition, encryption and MAC computation are performed in parallel, both directly on the plaintext. The outputs are transmitted together.

**Encryption Algorithm** $\text{AE.Enc}_K(m)$:
1. Compute the ciphertext $c \leftarrow \text{Enc}_{K_E}(m)$.
2. Compute the authentication tag $t \leftarrow \text{Tag}_{K_M}(m)$.
3. Output the composite ciphertext $C \leftarrow (c, t)$.

**Decryption Algorithm** $\text{AE.Dec}_K(C)$:
1. Parse $C$ as $(c, t)$.
2. Decrypt the ciphertext to recover the plaintext $m \leftarrow \text{Dec}_{K_E}(c)$.
3. Verify the tag by computing $b \leftarrow \text{Vfy}_{K_M}(m, t)$.
4. If $b = \text{fail}$, return $\bot$.
5. Otherwise, return $m$.

*Rigorous Reasoning:* E&M is generally insecure for general-purpose AE. Because the MAC tag is computed on the plaintext, a secure MAC (like a PRF-based MAC) may leak partial information about $m$ to an adversary observing $t$, thereby compromising the IND-CPA guarantee of the encryption scheme. Furthermore, E&M decrypts before verifying. If the MAC verification fails, the decryption still occurred, which can be problematic. E&M is only safe in narrow settings (e.g., when $\text{Enc}$ is a one-time pad or stream cipher, and the MAC is a random oracle, ensuring the tag reveals no information about $m$).

---
*Summary Table for Reference*
| Composition | MAC Input | Order of Operations | Security Guarantee |
|:---|:---|:---|:---|
| **EtM** | Ciphertext $c$ | Encrypt $\rightarrow$ MAC | Secure if $\text{Enc}$ is IND-CPA & $\text{MAC}$ is INT-CTXT |
| **MtE** | Plaintext $m$ | MAC $\rightarrow$ Encrypt | Secure if $\text{Enc}$ is CCA or structurally constrained |
| **E&M** | Plaintext $m$ | Parallel (Enc & MAC) | Generally insecure due to potential plaintext leakage |