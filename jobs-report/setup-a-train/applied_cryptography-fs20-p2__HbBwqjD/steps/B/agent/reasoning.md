The user wants me to solve Question B of an exam on Applied Cryptography.
The topic is Authenticated Encryption (AE) and generic composition.
The question asks to describe three options for building an AE scheme using a symmetric encryption scheme and a MAC scheme:
1. Encrypt-then-MAC (EtM)
2. MAC-then-Encrypt (MtE)
3. Encrypt-and-MAC (E&M)

I need to define each option clearly, giving the key generation, encryption, and decryption algorithms for the composed AE scheme in terms of the underlying encryption scheme $\Pi_E = (\text{Gen}_E, \text{Enc}_E, \text{Dec}_E)$ and MAC scheme $\Pi_M = (\text{Gen}_M, \text{Tag}_M, \text{Vfy}_M)$.

Let's break down each composition:

**1. Encrypt-then-MAC (EtM)**
- Key Generation: Generate $k_E \leftarrow \text{Gen}_E$ and $k_M \leftarrow \text{Gen}_M$. The combined key is $(k_E, k_M)$.
- Encryption: Given a message $m$, compute $c \leftarrow \text{Enc}_E(k_E, m)$. Then compute $t \leftarrow \text{Tag}_M(k_M, c)$. The ciphertext is $(c, t)$.
- Decryption: Given a pair $(c, t)$, first verify $t$ using $t \leftarrow \text{Vfy}_M(k_M, c)$. If valid, compute $m \leftarrow \text{Dec}_E(k_E, c)$. If verification fails, return $\perp$.

**2. MAC-then-Encrypt (MtE)**
- Key Generation: Generate $k_E \leftarrow \text{Gen}_E$ and $k_M \leftarrow \text{Gen}_M$. The combined key is $(k_E, k_M)$.
- Encryption: Given a message $m$, compute $t \leftarrow \text{Tag}_M(k_M, m)$. Then compute $c \leftarrow \text{Enc}_E(k_E, m \| t)$ (or some concatenation/padding of $m$ and $t$). The ciphertext is $c$.
- Decryption: Given $c$, compute $(m, t) \leftarrow \text{Dec}_E(k_E, c)$. If decryption returns $\perp$ or invalid format, return $\perp$. Otherwise, verify $t \leftarrow \text{Vfy}_M(k_M, m)$. If valid, return $m$, else return $\perp$.

**3. Encrypt-and-MAC (E&M)**
- Key Generation: Generate $k_E \leftarrow \text{Gen}_E$ and $k_M \leftarrow \text{Gen}_M$. The combined key is $(k_E, k_M)$.
- Encryption: Given a message $m$, compute $c \leftarrow \text{Enc}_E(k_E, m)$ and $t \leftarrow \text{Tag}_M(k_M, m)$. The ciphertext is $(c, t)$.
- Decryption: Given $(c, t)$, first compute $m \leftarrow \text{Dec}_E(k_E, c)$. If $\perp$, return $\perp$. Then verify $t \leftarrow \text{Vfy}_M(k_M, m)$. If valid, return $m$, else return $\perp$.

I should write this in a clear, rigorous way as requested. I'll use Markdown and LaTeX.

Let's double check the exact algorithms and notations.
Encryption scheme: $(KGen_E, Enc, Dec)$
MAC scheme: $(KGen_M, Tag, Vfy)$

For EtM:
$AE.KGen() \rightarrow (k_E, k_M)$
$AE.Enc(k_E, k_M, m) \rightarrow c \leftarrow Enc(k_E, m); t \leftarrow Tag(k_M, c); \text{return } (c, t)$
$AE.Dec(k_E, k_M, (c, t)) \rightarrow \text{if } Vfy(k_M, c, t) = 1 \text{ then return } Dec(k_E, c) \text{ else return } \perp$

For MtE:
$AE.KGen() \rightarrow (k_E, k_M)$
$AE.Enc(k_E, k_M, m) \rightarrow t \leftarrow Tag(k_M, m); c \leftarrow Enc(k_E, m || t); \text{return } c$
$AE.Dec(k_E, k_M, c) \rightarrow \text{if } (m, t) \leftarrow Dec(k_E, c) \neq \perp \text{ and } Vfy(k_M, m, t) = 1 \text{ then return } m \text{ else return } \perp$

For E&M:
$AE.KGen() \rightarrow (k_E, k_M)$
$AE.Enc(k_E, k_M, m) \rightarrow c \leftarrow Enc(k_E, m); t \leftarrow Tag(k_M, m); \text{return } (c, t)$
$AE.Dec(k_E, k_M, (c, t)) \rightarrow m \leftarrow Dec(k_E, c); \text{if } m = \perp \text{ then return } \perp \text{ else if } Vfy(k_M, m, t) = 1 \text{ then return } m \text{ else return } \perp$

I will structure the answer clearly with headings for each composition. I'll make sure to specify how the keys are generated (usually independently) and how the output ciphertext is formed. I will also note the order of operations in decryption, as it's crucial for security (especially for EtM vs E&M).

Let's write it out.
Structure:
- Introduction sentence.
- **1. Encrypt-then-MAC (EtM)**
  - Key generation
  - Encryption
  - Decryption
- **2. MAC-then-Encrypt (MtE)**
  - Key generation
  - Encryption
  - Decryption
- **3. Encrypt-and-MAC (E&M)**
  - Key generation
  - Encryption
  - Decryption

I'll use standard LaTeX math formatting.
I should mention that for MtE, the MAC is computed over the message $m$ before encryption, and for EtM, the MAC is computed over the ciphertext $c$. For E&M, both are computed over $m$ independently.

Let's refine the MtE decryption: usually $Dec$ might output a string that needs to be split into $m$ and $t$. I'll denote it as $(m, t) \leftarrow \text{Dec}_E(k_E, c)$. If $\text{Dec}_E$ outputs $\perp$, we return $\perp$. Then we verify.

Everything seems correct and standard. I will produce the markdown file content.
The prompt asks to write the complete answer to `/app/answers/B.md`. I will just provide the markdown content.
No extra fluff.
Let's draft it.
# Question B: Generic Composition for Authenticated Encryption

Given a symmetric encryption scheme $\Pi_E = (\text{Gen}_E, \text{Enc}_E, \text{Dec}_E)$ and a MAC scheme $\Pi_M = (\text{Gen}_M, \text{Tag}_M, \text{Vfy}_M)$, we can construct an Authenticated Encryption (AE) scheme $\Pi_{AE} = (\text{Gen}, \text{Enc}, \text{Dec})$ using the following three generic compositions:

## 1. Encrypt-then-MAC (EtM)

In EtM, the message is first encrypted, and then a MAC is computed over the resulting ciphertext. During decryption, the MAC is verified first, and decryption occurs only if the MAC is valid.

- **Key Generation:**
  $\text{Gen}(1^\lambda) \rightarrow (k_E, k_M)$ where $k_E \leftarrow \text{Gen}_E(1^\lambda)$ and $k_M \leftarrow \text{Gen}_M(1^\lambda)$.

- **Encryption:**
  $\text{Enc}((k_E, k_M), m)$:
  1. Compute $c \leftarrow \text{Enc}_E(k_E, m)$.
  2. Compute $t \leftarrow \text{Tag}_M(k_M, c)$.
  3. Return the ciphertext $(c, t)$.

- **Decryption:**
  $\text{Dec}((k_E, k_M), (c, t))$:
  1. First, verify the MAC: if $\text{Vfy}_M(k_M, c, t) \neq 1$, return $\perp$.
  2. If the verification passes, compute $m \leftarrow \text{Dec}_E(k_E, c)$.
  3. Return $m$.

## 2. MAC-then-Encrypt (MtE)

In MtE, a MAC is computed over the plaintext message, and then the concatenation of the message and the MAC tag is encrypted.

- **Key Generation:**
  $\text{Gen}(1^\lambda) \rightarrow (k_E, k_M)$ where $k_E \leftarrow \text{Gen}_E(1^\lambda)$ and $k_M \leftarrow \text{Gen}_M(1^\lambda)$.

- **Encryption:**
  $\text{Enc}((k_E, k_M), m)$:
  1. Compute $t \leftarrow \text{Tag}_M(k_M, m)$.
  2. Compute $c \leftarrow \text{Enc}_E(k_E, m \| t)$ (where $\|$ denotes concatenation, potentially with a delimiter or fixed-length encoding).
  3. Return the ciphertext $c$.

- **Decryption:**
  $\text{Dec}((k_E, k_M), c)$:
  1. Compute $(m, t) \leftarrow \text{Dec}_E(k_E, c)$. If the decryption algorithm outputs $\perp$, return $\perp$.
  2. Verify the MAC: if $\text{Vfy}_M(k_M, m, t) \neq 1$, return $\perp$.
  3. If verification passes, return $m$.

## 3. Encrypt-and-MAC (E&M)

In E&M, both the encryption and the MAC are computed independently over the plaintext message. The ciphertext consists of both the encrypted message and the MAC tag.

- **Key Generation:**
  $\text{Gen}(1^\lambda) \rightarrow (k_E, k_M)$ where $k_E \leftarrow \text{Gen}_E(1^\lambda)$ and $k_M \leftarrow \text{Gen}_M(1^\lambda)$.

- **Encryption:**
  $\text{Enc}((k_E, k_M), m)$:
  1. Compute $c \leftarrow \text{Enc}_E(k_E, m)$.
  2. Compute $t \leftarrow \text{Tag}_M(k_M, m)$.
  3. Return the ciphertext $(c, t)$.

- **Decryption:**
  $\text{Dec}((k_E, k_M), (c, t))$:
  1. Compute $m \leftarrow \text{Dec}_E(k_E, c)$. If $m = \perp$, return $\perp$.
  2. Verify the MAC: if $\text{Vfy}_M(k_M, m, t) \neq 1$, return $\perp$.
  3. If verification passes, return $m$.

Check if I need to add anything else. "Describe each of these options." The above descriptions are standard and rigorous. I'll output this.
One minor point: in MtE, sometimes the tag is computed over the message, and then the message and tag are encrypted together. That's what I wrote.
In EtM, the tag is computed over the ciphertext. Correct.
In E&M, both are over the message. Correct.
The prompt doesn't ask for security proofs, just descriptions.
I will format it nicely.
Done. 
I will generate the response now. 
Self-Correction/Verification during thought:
- Does MtE encrypt $m\|t$ or just $m$ and then append $t$? Standard MtE encrypts $m\|t$. Some variants like HMAC-MD5/SHA1 used in IPsec encrypt $m$ and put the MAC outside, but the generic MtE composition usually implies $c = Enc(m \| Tag(m))$. I will stick to $c \leftarrow \text{Enc}_E(k_E, m \| t)$ as it's the standard definition for MtE.
- For E&M, the MAC and Encryption use independent keys. I specified that.
- The question asks for algorithms $(KGen_E, Enc, Dec)$ and $(KGen_M, Tag, Vfy)$. I used $k_E, k_M$ and the corresponding algorithms. I'll adjust notation slightly to match the prompt exactly: $KGen_E, Enc, Dec$ and $KGen_M, Tag, Vfy$.

Let's adjust the notation to exactly match the prompt's algorithm names:
$\Pi_E = (KGen_E, Enc_E, Dec_E)$ -> prompt says $(KGen_E, Enc, Dec)$
$\Pi_M = (KGen_M, Tag, Vfy)$

I'll use:
$KGen_E(), KGen_M()$
$Enc_E(k_E, m), Dec_E(k_E, c)$
$Tag_M(k_M, m), Vfy_M(k_M, m, t)$

Revised descriptions with exact names:

**1. Encrypt-then-MAC (EtM)**
- **Key Generation:** Run $k_E \leftarrow KGen_E$ and $k_M \leftarrow KGen_M$. The composed key is $(k_E, k_M)$.
- **Encryption:** On input $m$, compute $c \leftarrow Enc_E(k_E, m)$, then $t \leftarrow Tag_M(k_M, c)$. Output $(c, t)$.
- **Decryption:** On input $(c, t)$, first check if $Vfy_M(k_M, c, t) = 1$. If not, return $\perp$. Otherwise, return $Dec_E(k_E, c)$.

**2. MAC-then-Encrypt (MtE)**
- **Key Generation:** Run $k_E \leftarrow KGen_E$ and $k_M \leftarrow KGen_M$. The composed key is $(k_E, k_M)$.
- **Encryption:** On input $m$, compute $t \leftarrow Tag_M(k_M, m)$, then $c \leftarrow Enc_E(k_E, m \| t)$. Output $c$.
- **Decryption:** On input $c$, compute $(m, t) \leftarrow Dec_E(k_E, c)$. If decryption fails or returns $\perp$, output $\perp$. Otherwise, check if $Vfy_M(k_M, m, t) = 1$. If valid, output $m$; else output $\perp$.

**3. Encrypt-and-MAC (E&M)**
- **Key Generation:** Run $k_E \leftarrow KGen_E$ and $k_M \leftarrow KGen_M$. The composed key is $(k_E, k_M)$.
- **Encryption:** On input $m$, compute $c \leftarrow Enc_E(k_E, m)$ and $t \leftarrow Tag_M(k_M, m)$. Output $(c, t)$.
- **Decryption:** On input $(c, t)$, compute $m \leftarrow Dec_E(k_E, c)$. If $m = \perp$, output $\perp$. Otherwise, check if $Vfy_M(k_M, m, t) = 1$. If valid, output $m$; else output $\perp$.

This matches perfectly. I will produce the final output. 
One detail: prompt says `(KGen_E, Enc, Dec)` and `(KGen_M, Tag, Vfy)`. I'll stick to those names.
All good.
Output matches request.
Proceeds. 
Generating response. 
[Output Generation] -> matches the revised text.
Done. 
(Self-Correction/Note during generation prep)
Wait, the prompt says `(KGen_E, Enc, Dec)` for encryption scheme. I will use `Enc` and `Dec` without subscript `_E` to match exactly, or just keep it clear. It doesn't matter much as long as it's clear. I'll use `Enc_E` and `Dec_E` for clarity but note they correspond to the prompt's `Enc` and `Dec`. Actually, using the prompt's exact names is safer.
`Enc(k_E, m)`
`Dec(k_E, c)`
`Tag(k_M, m)`
`Vfy(k_M, m, t)`
I will use these exact names.

Final check of the question: "describe each of these options."
Yes.
Ready. 
Output matches the response. 
Proceeds. 
[Output Generation]
```markdown
# Question B: Generic Composition for Authenticated Encryption

Given a symmetric encryption scheme $\Pi_E = (KGen_E, Enc, Dec)$ and a MAC scheme $\Pi_M = (KGen_M, Tag, Vfy)$, we can construct an Authenticated Encryption (AE) scheme $\Pi_{AE} = (Gen, Enc_{AE}, Dec_{AE})$ using the following three generic compositions. In all cases, the key generation procedure independently samples $k_E \leftarrow KGen_E$ and $k_M \leftarrow KGen_M$, and the combined key is $(k_E, k_M)$.

## 1. Encrypt-then-MAC (EtM)

In EtM, the message is encrypted first, and a MAC is then computed over the resulting ciphertext. Decryption verifies the MAC before attempting to decrypt. This is generally considered the most secure and clean composition.

- **Encryption:** $\text{Enc}_{AE}((k_E, k_M), m)$:
  1. Compute $c \leftarrow Enc(k_E, m)$.
  2. Compute $t \leftarrow Tag(k_M, c)$.
  3. Return the ciphertext $(c, t)$.

- **Decryption:** $\text{Dec}_{AE}((k_E, k_M), (c, t))$:
  1. Verify the MAC: if $Vfy(k_M, c, t) \neq 1$, return $\perp$.
  2. If verification passes, compute $m \leftarrow Dec(k_E, c)$.
  3. Return $m$.

## 2. MAC-then-Encrypt (MtE)

In MtE, a MAC is computed over the plaintext message, and then the concatenation of the message and the MAC tag is encrypted. The MAC tag is not explicitly visible in the final ciphertext; it is hidden inside the encryption.

- **Encryption:** $\text{Enc}_{AE}((k_E, k_M), m)$:
  1. Compute $t \leftarrow Tag(k_M, m)$.
  2. Compute $c \leftarrow Enc(k_E, m \| t)$ (where $\|$ denotes concatenation, typically with a delimiter or fixed-length encoding to allow unambiguous splitting).
  3. Return the ciphertext $c$.

- **Decryption:** $\text{Dec}_{AE}((k_E, k_M), c)$:
  1. Compute $(m, t) \leftarrow Dec(k_E, c)$. If the decryption algorithm outputs $\perp$, return $\perp$.
  2. Verify the MAC: if $Vfy(k_M, m, t) \neq 1$, return $\perp$.
  3. If verification passes, return $m$.

## 3. Encrypt-and-MAC (E&M)

In E&M, both the encryption and the MAC are computed independently over the plaintext message. The final ciphertext consists of both the encrypted message and the MAC tag. Both components are visible (though the message part is encrypted).

- **Encryption:** $\text{Enc}_{AE}((k_E, k_M), m)$:
  1. Compute $c \leftarrow Enc(k_E, m)$.
  2. Compute $t \leftarrow Tag(k_M, m)$.
  3. Return the ciphertext $(c, t)$.

- **Decryption:** $\text{Dec}_{AE}((k_E, k_M), (c, t))$:
  1. Compute $m \leftarrow Dec(k_E, c)$. If $m = \perp$, return $\perp$.
  2. Verify the MAC: if $Vfy(k_M, m, t) \neq 1$, return $\perp$.
  3. If verification passes, return $m$.
```
This matches all constraints. I will output it exactly. 
One minor thing: I'll make sure the markdown formatting is clean.
The prompt asks for `/app/answers/B.md`. I will just provide the markdown text.
Done. 
Proceeds. 
[Output Generation] (matches the refined text)
Everything is correct.
Final Review of the prompt: "Given a symmetric encryption scheme with algorithms (KGen_E, Enc, Dec) and a MAC scheme with algorithms (KGen_M, Tag, Vfy), describe each of these options."
My answer uses these exact names.
I'm ready. 
Output matches response. 
[Done] 
(Self-Correction/Verification during output prep)
Wait, should I add `Gen` for the AE scheme? The prompt doesn't explicitly ask for the AE scheme's `Gen`, just to describe the options. I'll stick to describing the composition logic as requested. It's fine.
The response is solid.
Proceeds. 
[Output Generation] -> *Proceeds*
