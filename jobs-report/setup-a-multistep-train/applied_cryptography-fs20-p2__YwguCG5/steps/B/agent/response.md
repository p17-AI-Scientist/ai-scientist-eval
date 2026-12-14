

To construct an Authenticated Encryption (AE) scheme using generic composition, we combine a symmetric encryption scheme $\Pi_E = (\text{KGen}_E, \text{Enc}_E, \text{Dec}_E)$ with a Message Authentication Code (MAC) scheme $\Pi_M = (\text{KGen}_M, \text{Tag}_M, \text{Vfy}_M)$. The three standard compositions are **Encrypt-then-MAC (EtM)**, **MAC-then-Encrypt (MtE)**, and **Encrypt-and-MAC (E&M)**. 

Below are the descriptions of the combined AE scheme $\Pi = (\text{KGen}, \text{Enc}, \text{Dec})$ for each option.

---

### 1. Encrypt-then-MAC (EtM)

In this composition, the encryption algorithm is applied to the message first, and then the MAC is computed over the resulting ciphertext. This is generally considered the most robust composition.

*   **Key Generation (`KGen`):**
    The composite key generation algorithm samples independent keys for the encryption and MAC schemes:
    $$(k_E, k_M) \leftarrow \text{KGen}_E(1^\lambda) \times \text{KGen}_M(1^\lambda)$$
    The composite key is defined as $k = (k_E, k_M)$.

*   **Encryption (`Enc`):**
    Given a key $k = (k_E, k_M)$ and a message $m$:
    1. Compute the ciphertext: $c \leftarrow \text{Enc}_E(k_E, m)$
    2. Compute the authentication tag: $t \leftarrow \text{Tag}_M(k_M, c)$
    3. Return the combined output $(c, t)$.

*   **Decryption (`Dec`):**
    Given a key $k = (k_E, k_M)$ and a combined input $(c, t)$:
    1. Verify the tag: If $\text{Vfy}_M(k_M, (c, t)) = 0$, return $\bot$ (rejection).
    2. If the tag is valid, decrypt the ciphertext: $m \leftarrow \text{Dec}_E(k_E, c)$.
    3. Return the decrypted message $m$.

---

### 2. MAC-then-Encrypt (MtE)

In this composition, the MAC is computed over the plaintext, and the resulting tag is concatenated to the message before encryption.

*   **Key Generation (`KGen`):**
    $$(k_E, k_M) \leftarrow \text{KGen}_E(1^\lambda) \times \text{KGen}_M(1^\lambda)$$
    The composite key is $k = (k_E, k_M)$.

*   **Encryption (`Enc`):**
    Given a key $k = (k_E, k_M)$ and a message $m$:
    1. Compute the authentication tag: $t \leftarrow \text{Tag}_M(k_M, m)$
    2. Concatenate the message and tag to form $m' = m \| t$ (assuming a deterministic separation or fixed tag length).
    3. Compute the ciphertext: $c \leftarrow \text{Enc}_E(k_E, m')$
    4. Return the ciphertext $c$.

*   **Decryption (`Dec`):**
    Given a key $k = (k_E, k_M)$ and a ciphertext $c$:
    1. Decrypt the ciphertext to recover the plaintext and tag: $(m, t) \leftarrow \text{Dec}_E(k_E, c)$. If decryption fails, return $\bot$.
    2. Verify the tag: If $\text{Vfy}_M(k_M, (m, t)) = 0$, return $\bot$.
    3. If the tag is valid, return the message $m$.

---

### 3. Encrypt-and-MAC (E&M)

In this composition, encryption and the MAC tag are computed independently over the same plaintext, and the results are concatenated.

*   **Key Generation (`KGen`):**
    $$(k_E, k_M) \leftarrow \text{KGen}_E(1^\lambda) \times \text{KGen}_M(1^\lambda)$$
    The composite key is $k = (k_E, k_M)$.

*   **Encryption (`Enc`):**
    Given a key $k = (k_E, k_M)$ and a message $m$:
    1. Compute the ciphertext: $c \leftarrow \text{Enc}_E(k_E, m)$
    2. Compute the authentication tag: $t \leftarrow \text{Tag}_M(k_M, m)$
    3. Return the combined output $(c, t)$.

*   **Decryption (`Dec`):**
    Given a key $k = (k_E, k_M)$ and a combined input $(c, t)$:
    1. Decrypt the ciphertext to obtain the plaintext: $m \leftarrow \text{Dec}_E(k_E, c)$. If decryption fails, return $\bot$.
    2. Verify the tag: If $\text{Vfy}_M(k_M, (m, t)) = 0$, return $\bot$.
    3. If the tag is valid, return the message $m$.