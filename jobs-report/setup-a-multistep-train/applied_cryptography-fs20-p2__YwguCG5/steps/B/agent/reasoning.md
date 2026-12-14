The user wants me to answer Question B of an "Applied Cryptography" exam.
The question asks to describe three generic compositions of a symmetric encryption scheme and a MAC scheme to build an Authenticated Encryption (AE) scheme: Encrypt-then-MAC (EtM), MAC-then-Encrypt (MtE), and Encrypt-and-MAC (E&M).

Input:
Symmetric Encryption Scheme $\Pi_E = (\text{KGen}_E, \text{Enc}, \text{Dec})$
MAC Scheme $\Pi_M = (\text{KGen}_M, \text{Tag}, \text{Vfy})$

I need to define the combined scheme $\Pi = (\text{KGen}, \text{Enc}, \text{Dec})$ for each of the three compositions.

1.  **Encrypt-then-MAC (EtM)**
    *   Key generation: Generate $K_E$ for encryption and $K_M$ for MAC.
    *   Encryption: Compute $C \leftarrow \text{Enc}(K_E, M)$. Compute $T \leftarrow \text{Tag}(K_M, C)$. Output $(C, T)$.
    *   Decryption: Parse input as $(C, T)$. Verify $T$ using $\text{Vfy}(K_M, C)$. If valid, output $M \leftarrow \text{Dec}(K_E, C)$; else output $\perp$.

2.  **MAC-then-Encrypt (MtE)**
    *   Key generation: Generate $K_E$ and $K_M$.
    *   Encryption: Compute $T \leftarrow \text{Tag}(K_M, M)$. Compute $C \leftarrow \text{Enc}(K_E, (M, T))$ or just $\text{Enc}(K_E, M \| T)$. Output $C$.
    *   Decryption: Compute $(M, T) \leftarrow \text{Dec}(K_E, C)$. If $\text{Dec}$ fails or outputs $\perp$, return $\perp$. Verify $T$ using $\text{Vfy}(K_M, M)$. If valid, return $M$; else return $\perp$.

3.  **Encrypt-and-MAC (E&M)**
    *   Key generation: Generate $K_E$ and $K_M$.
    *   Encryption: Compute $C \leftarrow \text{Enc}(K_E, M)$. Compute $T \leftarrow \text{Tag}(K_M, M)$. Output $(C, T)$.
    *   Decryption: Parse input as $(C, T)$. Compute $M' \leftarrow \text{Dec}(K_E, C)$. If $\text{Dec}$ fails, return $\perp$. Verify $T$ using $\text{Vfy}(K_M, M')$. If valid, return $M'$; else return $\perp$.

I should write this down clearly, defining the algorithms for the composed scheme in each case.

Structure of the answer:
- Brief intro.
- Section for Encrypt-then-MAC (EtM). Define KeyGen, Encrypt, Decrypt.
- Section for MAC-then-Encrypt (MtE). Define KeyGen, Encrypt, Decrypt.
- Section for Encrypt-and-MAC (E&M). Define KeyGen, Encrypt, Decrypt.
- Use standard notation.

Let's refine the notation.
$\Pi_E = (\text{Gen}_E, \text{Enc}_E, \text{Dec}_E)$
$\Pi_M = (\text{Gen}_M, \text{Tag}_M, \text{Vfy}_M)$

**Encrypt-then-MAC (EtM)**
- $\text{Gen}(1^\lambda)$: Parse as $(k_E, k_M) \leftarrow \text{Gen}_E(1^\lambda) \times \text{Gen}_M(1^\lambda)$.
- $\text{Enc}(k, m)$: Compute $c \leftarrow \text{Enc}_E(k_E, m)$. Compute $t \leftarrow \text{Tag}_M(k_M, c)$. Return $(c, t)$.
- $\text{Dec}(k, (c, t))$: If $\text{Vfy}_M(k_M, (c, t)) = 0$, return $\bot$. Else, return $\text{Dec}_E(k_E, c)$.

**MAC-then-Encrypt (MtE)**
- $\text{Gen}(1^\lambda)$: Parse as $(k_E, k_M)$.
- $\text{Enc}(k, m)$: Compute $t \leftarrow \text{Tag}_M(k_M, m)$. Compute $c \leftarrow \text{Enc}_E(k_E, m \| t)$. Return $c$.
- $\text{Dec}(k, c)$: If $c$ is invalid for $\text{Dec}_E$, return $\bot$. Else, compute $(m, t) \leftarrow \text{Dec}_E(k_E, c)$. If $\text{Vfy}_M(k_M, (m, t)) = 0$, return $\bot$. Else, return $m$.

**Encrypt-and-MAC (E&M)**
- $\text{Gen}(1^\lambda)$: Parse as $(k_E, k_M)$.
- $\text{Enc}(k, m)$: Compute $c \leftarrow \text{Enc}_E(k_E, m)$. Compute $t \leftarrow \text{Tag}_M(k_M, m)$. Return $(c, t)$.
- $\text{Dec}(k, (c, t))$: Compute $m \leftarrow \text{Dec}_E(k_E, c)$. If $m$ is invalid, return $\bot$. Else, if $\text{Vfy}_M(k_M, (m, t)) = 0$, return $\bot$. Else, return $m$.

I will present these clearly. I should mention that EtM is generally the recommended composition (proven secure if Enc is IND-CPA and MAC is EUF-CMA), MtE can have issues with padding leaks (though often used in protocols like TLS 1.0/1.1), and E&M might leak information if the encryption scheme doesn't hide the MAC tag (e.g. ECB mode or if the MAC is short and compresses). The prompt just asks to *describe* them, so providing the algorithms is sufficient.

Double check the prompt: "describe each of these options."
I will write the algorithms for the composed scheme $\Pi = (\text{KGen}, \text{Enc}, \text{Dec})$.

Drafting the content:
**Encrypt-then-MAC (EtM)**
In this composition, the encryption algorithm is applied first to the message, and then a MAC is computed over the resulting ciphertext.
- **Key Generation:** $\text{KGen}(1^\lambda)$: Generate keys $k_E \leftarrow \text{KGen}_E(1^\lambda)$ and $k_M \leftarrow \text{KGen}_M(1^\lambda)$. The composite key is $k = (k_E, k_M)$.
- **Encryption:** $\text{Enc}(k, m)$: Compute ciphertext $c \leftarrow \text{Enc}_E(k_E, m)$. Compute tag $t \leftarrow \text{Tag}_M(k_M, c)$. Return the pair $(c, t)$.
- **Decryption:** $\text{Dec}(k, (c, t))$: First verify the tag by checking if $\text{Vfy}_M(k_M, (c, t)) = 1$. If the tag is invalid, return $\bot$. Otherwise, decrypt the ciphertext $m \leftarrow \text{Dec}_E(k_E, c)$ and return the result.

**MAC-then-Encrypt (MtE)**
In this composition, a MAC is computed over the plaintext, and the resulting tag is concatenated with the plaintext before being encrypted.
- **Key Generation:** $\text{KGen}(1^\lambda)$: Generate keys $k_E \leftarrow \text{KGen}_E(1^\lambda)$ and $k_M \leftarrow \text{KGen}_M(1^\lambda)$. The composite key is $k = (k_E, k_M)$.
- **Encryption:** $\text{Enc}(k, m)$: Compute tag $t \leftarrow \text{Tag}_M(k_M, m)$. Concatenate the message and tag to form $m' = m \| t$. Compute ciphertext $c \leftarrow \text{Enc}_E(k_E, m')$. Return $c$.
- **Decryption:** $\text{Dec}(k, c)$: Decrypt the ciphertext $(m \| t) \leftarrow \text{Dec}_E(k_E, c)$. If decryption fails, return $\bot$. Verify the tag by checking if $\text{Vfy}_M(k_M, (m, t)) = 1$. If valid, return $m$; otherwise return $\bot$.

**Encrypt-and-MAC (E&M)**
In this composition, both encryption and MAC are computed independently over the plaintext, and their outputs are concatenated.
- **Key Generation:** $\text{KGen}(1^\lambda)$: Generate keys $k_E \leftarrow \text{KGen}_E(1^\lambda)$ and $k_M \leftarrow \text{KGen}_M(1^\lambda)$. The composite key is $k = (k_E, k_M)$.
- **Encryption:** $\text{Enc}(k, m)$: Compute ciphertext $c \leftarrow \text{Enc}_E(k_E, m)$. Compute tag $t \leftarrow \text{Tag}_M(k_M, m)$. Return the pair $(c, t)$.
- **Decryption:** $\text{Dec}(k, (c, t))$: Decrypt the ciphertext $m \leftarrow \text{Dec}_E(k_E, c)$. If decryption fails, return $\bot$. Verify the tag by checking if $\text{Vfy}_M(k_M, (m, t)) = 1$. If valid, return $m$; otherwise return $\bot$.

The descriptions are rigorous and follow standard cryptographic definitions. I will format them nicely in Markdown.
I'll output just the answer for B.md as requested.
Wait, "Write your complete answer to `/app/answers/B.md`".
I will write the text directly.

One minor point: MtE decryption parses $c$ into $m$ and $t$. Usually, one assumes a fixed length tag or a separator. I'll just write $(m, t) \leftarrow \text{Dec}_E(k_E, c)$ assuming standard parsing.
For E&M, note that it might not provide IND-CPA security if the MAC output is visible (e.g. if the encryption is stream cipher and MAC is short). But the prompt just asks to describe them. I'll stick to the algorithmic description.

Final check of the steps.
EtM: Encrypt -> Tag.
MtE: Tag -> Encrypt.
E&M: Encrypt + Tag.

Looks correct.
I will generate the response now.
