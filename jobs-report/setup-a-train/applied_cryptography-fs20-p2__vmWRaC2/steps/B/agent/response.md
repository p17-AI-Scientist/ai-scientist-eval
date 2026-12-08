

# Question B: Generic Composition of Encryption and MAC

Let $\Pi_E = (\text{KGen}_E, \text{Enc}, \text{Dec})$ be a symmetric encryption scheme and $\Pi_M = (\text{KGen}_M, \text{Tag}, \text{Vfy})$ be a message authentication code (MAC) scheme. To construct an Authenticated Encryption (AE) scheme, we generate independent keys $(k_E, k_M) \leftarrow \text{KGen}_E \times \text{KGen}_M$. 

Below are the descriptions of the three generic composition methods: Encrypt-then-MAC (EtM), MAC-then-Encrypt (MtE), and Encrypt-and-MAC (E&M).

## 1. Encrypt-then-MAC (EtM)

In the **Encrypt-then-MAC** construction, the message is first encrypted, and the authentication tag is computed over the resulting ciphertext. This is the most secure and standard composition.

*   **Encryption:** On input message $m$:
    1. Compute the ciphertext $c \leftarrow \text{Enc}_{k_E}(m)$.
    2. Compute the authentication tag $\tau \leftarrow \text{Tag}_{k_M}(c)$.
    3. Output the ciphertext pair $(c, \tau)$.

*   **Decryption:** On input a pair $(c, \tau)$:
    1. First, verify the tag by checking if $\text{Vfy}_{k_M}(c, \tau) = 1$.
    2. If verification fails, output $\bot$ immediately.
    3. If verification succeeds, compute $m \leftarrow \text{Dec}_{k_E}(c)$ and output $m$.

## 2. MAC-then-Encrypt (MtE)

In **MAC-then-Encrypt**, the tag is computed over the plaintext message, and then the plaintext concatenated with the tag is encrypted.

*   **Encryption:** On input message $m$:
    1. Compute the authentication tag $\tau \leftarrow \text{Tag}_{k_M}(m)$.
    2. Concatenate the message and the tag to form $m' = m \parallel \tau$.
    3. Encrypt the concatenated string to get $c \leftarrow \text{Enc}_{k_E}(m')$.
    4. Output the ciphertext $c$.

*   **Decryption:** On input ciphertext $c$:
    1. First, decrypt to get $m' \leftarrow \text{Dec}_{k_E}(c)$.
    2. If decryption fails or results in $\bot$, output $\bot$.
    3. Parse $m'$ into $m \parallel \tau$.
    4. Verify the tag by checking if $\text{Vfy}_{k_M}(m, \tau) = 1$.
    5. If verification succeeds, output $m$; otherwise, output $\bot$.

## 3. Encrypt-and-MAC (E&M)

In **Encrypt-and-MAC**, the encryption of the message and the MAC tag of the message are computed independently and sent together.

*   **Encryption:** On input message $m$:
    1. Compute the ciphertext $c \leftarrow \text{Enc}_{k_E}(m)$.
    2. Independently compute the tag $\tau \leftarrow \text{Tag}_{k_M}(m)$.
    3. Output the pair $(c, \tau)$.

*   **Decryption:** On input a pair $(c, \tau)$:
    1. First, decrypt the ciphertext to obtain $m \leftarrow \text{Dec}_{k_E}(c)$.
    2. If decryption fails or results in $\bot$, output $\bot$.
    3. Verify the tag by checking if $\text{Vfy}_{k_M}(m, \tau) = 1$.
    4. If verification succeeds, output $m$; otherwise, output $\bot$.