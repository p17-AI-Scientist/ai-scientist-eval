# Problem 2, Question B

## EtM (Encrypt-then-MAC)

EtM (Encrypt-then-MAC) is a method for composing a symmetric encryption scheme and a MAC scheme. In this method, the plaintext is first encrypted using the encryption scheme, and then the ciphertext is authenticated using the MAC scheme. The algorithms for EtM are defined as follows:

1. **Key Generation (KGen)**: Generate a key for the encryption scheme using $KGen_E$ and a key for the MAC scheme using $KGen_M$. The combined key is $(K_E, K_M)$.
2. **Encryption (Enc)**: To encrypt a plaintext $m$, first compute the ciphertext $c$ as $Enc(K_E, m)$, then compute the tag $t$ as $Tag(K_M, c)$. The output is $(c, t)$.
3. **Decryption (Dec)**: To decrypt a ciphertext $(c, t)$, first verify the tag $t$ using $Vfy(K_M, c, t)$. If the verification fails, output $\bot$. Otherwise, compute the plaintext $m$ as $Dec(K_E, c)$ and output $m$.

EtM provides both confidentiality and integrity. The encryption step ensures confidentiality, while the MAC step ensures integrity.

## MtE (MAC-then-Encrypt)

MtE (MAC-then-Encrypt) is another method for composing a symmetric encryption scheme and a MAC scheme. In this method, the plaintext is first authenticated using the MAC scheme, and then the plaintext and the tag are encrypted using the encryption scheme. The algorithms for MtE are defined as follows:

1. **Key Generation (KGen)**: Generate a key for the encryption scheme using $KGen_E$ and a key for the MAC scheme using $KGen_M$. The combined key is $(K_E, K_M)$.
2. **Encryption (Enc)**: To encrypt a plaintext $m$, first compute the tag $t$ as $Tag(K_M, m)$, then compute the ciphertext $c$ as $Enc(K_E, (m, t))$. The output is $c$.
3. **Decryption (Dec)**: To decrypt a ciphertext $c$, first compute the plaintext and tag $(m, t)$ as $Dec(K_E, c)$. Then verify the tag $t$ using $Vfy(K_M, m, t)$. If the verification fails, output $\bot$. Otherwise, output $m$.

MtE also provides both confidentiality and integrity. The MAC step ensures integrity, while the encryption step ensures confidentiality.

## E&M (Encrypt-and-MAC)

E&M (Encrypt-and-MAC) is a method for composing a symmetric encryption scheme and a MAC scheme. In this method, the plaintext is encrypted using the encryption scheme, and the plaintext is authenticated using the MAC scheme. The algorithms for E&M are defined as follows:

1. **Key Generation (KGen)**: Generate a key for the encryption scheme using $KGen_E$ and a key for the MAC scheme using $KGen_M$. The combined key is $(K_E, K_M)$.
2. **Encryption (Enc)**: To encrypt a plaintext $m$, compute the ciphertext $c$ as $Enc(K_E, m)$ and the tag $t$ as $Tag(K_M, m)$. The output is $(c, t)$.
3. **Decryption (Dec)**: To decrypt a ciphertext $(c, t)$, first compute the plaintext $m$ as $Dec(K_E, c)$. Then verify the tag $t$ using $Vfy(K_M, m, t)$. If the verification fails, output $\bot$. Otherwise, output $m$.

E&M provides both confidentiality and integrity. The encryption step ensures confidentiality, while the MAC step ensures integrity. However, E&M is generally considered less secure than EtM because the plaintext is authenticated before encryption, which can lead to security vulnerabilities.