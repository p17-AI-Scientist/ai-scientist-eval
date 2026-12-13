# Problem 2 (25 points)

## Problem context

This question concerns Authenticated Encryption (AE) and the use of generic composition to achieve it.

## Question E (5 points)

### Example of EtM Construction Failure with Shared Key

Consider the following example involving CBC-mode encryption and CBC-MAC, where the same key is used in both the symmetric encryption and MAC scheme components. We will restrict the message space to messages of length $n$ blocks, where $n$ is a positive integer.

#### Symmetric Encryption Scheme (CBC-mode)

1. **Key Generation (KGen):**
   - Generate a key $k$ and an initialisation vector (IV) $iv$ uniformly at random.
   - The key is $(k, iv)$.

2. **Encryption (Enc):**
   - Given a plaintext $m = (m_1, m_2, \dots, m_n)$, compute the ciphertext $c = (c_1, c_2, \dots, c_n)$ as follows:
     - $c_1 = \text{AES}_k(iv \oplus m_1)$
     - $c_i = \text{AES}_k(c_{i-1} \oplus m_i)$ for $i = 2, \dots, n$.

3. **Decryption (Dec):**
   - Given a ciphertext $c = (c_1, c_2, \dots, c_n)$, compute the plaintext $m = (m_1, m_2, \dots, m_n)$ as follows:
     - $m_1 = \text{AES}^{-1}_k(c_1) \oplus iv$
     - $m_i = \text{AES}^{-1}_k(c_i) \oplus c_{i-1}$ for $i = 2, \dots, n$.

#### MAC Scheme (CBC-MAC)

1. **Key Generation (KGen):**
   - Generate a key $k$ and an initialisation vector (IV) $iv$ uniformly at random.
   - The key is $(k, iv)$.

2. **Tagging (Tag):**
   - Given a message $m = (m_1, m_2, \dots, m_n)$, compute the tag $t$ as follows:
     - $x_1 = iv \oplus m_1$
     - $x_i = x_{i-1} \oplus m_i$ for $i = 2, \dots, n$.
     - $t = \text{AES}_k(x_n)$.

3. **Verification (Vfy):**
   - Given a message $m = (m_1, m_2, \dots, m_n)$ and a tag $t$, compute $t'$ as in the Tagging algorithm and output 1 if $t' = t$ and 0 otherwise.

#### EtM Construction with Shared Key

In the EtM construction, the same key $(k, iv)$ is used for both the symmetric encryption scheme and the MAC scheme. The algorithms for the EtM construction are as follows:

1. **Key Generation (KGen):**
   - Generate a key $k$ and an initialisation vector (IV) $iv$ uniformly at random.
   - The AE key is $(k, iv)$.

2. **Encryption (Enc):**
   - Given a plaintext $m = (m_1, m_2, \dots, m_n)$, encrypt it using the symmetric encryption scheme to get the ciphertext $c = (c_1, c_2, \dots, c_n)$.
   - Compute the MAC tag $t$ over $c$ using the MAC scheme.
   - The ciphertext is $(c, t)$.

3. **Decryption (Dec):**
   - Given a ciphertext $(c, t)$, verify the MAC tag using $t' = \text{Vfy}(k, c)$.
   - If the verification fails, output $\bot$.
   - Otherwise, decrypt the ciphertext using the symmetric encryption scheme to get the plaintext $m = (m_1, m_2, \dots, m_n)$.

#### Attacks on the EtM Construction with Shared Key

1. **Confidentiality Attack:**
   - The adversary can choose two plaintexts $m_0$ and $m_1$ of length $n$ blocks.
   - The adversary can encrypt $m_0$ using the symmetric encryption scheme to get the ciphertext $c_0$.
   - The adversary can then flip a random bit $b \xleftarrow{\$}\\\{0,1\\\}$ and create a new ciphertext $c_b$ by encrypting $m_b$ using the symmetric encryption scheme.
   - The adversary can then create a new MAC tag $t_b$ over $c_b$ using the MAC scheme.
   - The adversary sends the pair $(c_b, t_0)$ to the decryption oracle.
   - If the decryption oracle accepts the pair $(c_b, t_0)$, the adversary outputs $b' = b$. Otherwise, the adversary outputs $b' = 1 - b$.
   - In this attack, the adversary is able to distinguish between the encryptions of $m_0$ and $m_1$ by exploiting the fact that the MAC tag is computed over the ciphertext using the same key as the symmetric encryption scheme. This attack demonstrates that the EtM construction fails to achieve confidentiality when the same key is used in both the symmetric encryption and MAC scheme components.

2. **Integrity Attack:**
   - The adversary can choose a plaintext $m$ of length $n$ blocks and encrypt it using the symmetric encryption scheme to get the ciphertext $c$.
   - The adversary can then create a new ciphertext $c'$ by flipping a random bit in $c$.
   - The adversary can then create a new MAC tag $t'$ over $c'$ using the MAC scheme.
   - The adversary sends the pair $(c', t')$ to the decryption oracle.
   - If the decryption oracle accepts the pair $(c', t')$, the adversary outputs a valid ciphertext for a plaintext of its choice that was not produced by the legitimate encryption algorithm.
   - In this attack, the adversary is able to generate a valid ciphertext for a plaintext of its choice by exploiting the fact that the MAC tag is computed over the ciphertext using the same key as the symmetric encryption scheme. This attack demonstrates that the EtM construction fails to achieve integrity when the same key is used in both the symmetric encryption and MAC scheme components.

Therefore, the EtM construction can fail to provide AE security if the same key is used in both the symmetric encryption and MAC scheme components, as demonstrated by the above attacks on confidentiality and integrity.