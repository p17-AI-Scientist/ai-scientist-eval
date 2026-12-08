The user wants me to answer Question B of an "Applied Cryptography" exam.
The question asks to describe three ways of composing a symmetric encryption scheme and a MAC scheme to build an Authenticated Encryption (AE) scheme:
1. Encrypt-and-MAC (EtM)
2. Mac-then-Encrypt (MtE)
3. Encrypt-and-Verify (E&M)

I need to describe each option using the given algorithm definitions:
- Symmetric encryption: $(\text{KGen}_E, \text{Enc}, \text{Dec})$
- MAC scheme: $(\text{KGen}_M, \text{Tag}, \text{Vfy})$

I should write the answer in Markdown, with rigorous reasoning, suitable for a written exam.
The output should only contain the answer file content, saved to `/app/answers/B.md` (but I just output the text as requested).

Let's define the composed AE scheme $\Pi = (\text{KGen}, \text{AE.Enc}, \text{AE.Dec})$.
Key generation: $(K_E, K_M) \leftarrow (\text{KGen}_E, \text{KGen}_M)(1^\lambda)$. So $K = (K_E, K_M)$.

1. **Encrypt-then-MAC (EtM)**:
   - Encryption: $c \leftarrow \text{Enc}_{K_E}(m)$, then $t \leftarrow \text{Tag}_{K_M}(c)$, output ciphertext $(c, t)$.
   - Decryption: Given $(c, t)$, first verify $t$ using $\text{Vfy}_{K_M}(c, t)$. If valid, compute $m \leftarrow \text{Dec}_{K_E}(c)$, else return $\bot$.

2. **MAC-then-Encrypt (MtE)**:
   - Encryption: $t \leftarrow \text{Tag}_{K_M}(m)$, then $c \leftarrow \text{Enc}_{K_E}(m \| t)$, output $c$.
   - Decryption: $m \| t \leftarrow \text{Dec}_{K_E}(c)$, then verify $t$ using $\text{Vfy}_{K_M}(m, t)$. If valid, return $m$, else return $\bot$.

3. **Encrypt-and-MAC (E&M)**:
   - Encryption: $c \leftarrow \text{Enc}_{K_E}(m)$, then $t \leftarrow \text{Tag}_{K_M}(m)$, output ciphertext $(c, t)$.
   - Decryption: Verify $t$ using $\text{Vfy}_{K_M}(m?, t)$ - wait, usually E&M verifies on $m$, but during decryption we don't have $m$ yet. Actually, E&M is typically defined such that both $c$ and $t$ are computed from $m$. For decryption, we usually decrypt first to get $m$, then verify $t$ against $m$. Or sometimes verify $t$ on the plaintext. Let's stick to the standard definition: $t \leftarrow \text{Tag}_{K_M}(m)$, $c \leftarrow \text{Enc}_{K_E}(m)$, output $(c, t)$. Decryption: $m \leftarrow \text{Dec}_{K_E}(c)$, then $\text{Vfy}_{K_M}(m, t)$. If valid, return $m$, else $\bot$.
   Wait, is E&M defined as computing tag on $m$ and encrypting $m$? Yes.
   Let's double check standard definitions (e.g., Bellare & Ristenpart).
   EtM: $c = \text{Enc}(m)$, $t = \text{MAC}(c)$, CT = $(c, t)$. Decrypt: verify $t$ on $c$, then decrypt.
   MtE: $t = \text{MAC}(m)$, $c = \text{Enc}(m \| t)$, CT = $c$. Decrypt: decrypt to get $m \| t$, verify $t$ on $m$.
   E&M: $c = \text{Enc}(m)$, $t = \text{MAC}(m)$, CT = $(c, t)$. Decrypt: decrypt to get $m$, verify $t$ on $m$.

   Wait, some sources define E&M as computing MAC on $m$ and then encrypting $m$ (maybe with a separate key or same key). But the standard trio is:
   - EtM: MAC on ciphertext.
   - MtE: MAC on plaintext, then encrypt (plaintext || tag).
   - E&M: MAC on plaintext AND encrypt plaintext, sending both unauthenticated? No, that doesn't make sense for confidentiality if MAC is on plaintext. But E&M is a valid composition if the MAC is a PRF/secure MAC and encryption is a stream cipher or one-time pad, but for general schemes, E&M is generally insecure against plaintext recovery if the MAC leaks info about $m$. However, the question just asks to *describe* each option, not necessarily to analyze their security (though adding a brief note on security is good for a 6-point exam question).

Let's write out the descriptions clearly with pseudocode.

Structure of the answer:
- Introduction: Define the key generation for the composed scheme.
- For each composition (EtM, MtE, E&M):
  - Provide the Encryption algorithm pseudocode.
  - Provide the Decryption algorithm pseudocode.
  - Briefly explain the structure.
- (Optional but recommended) Brief security remarks to show rigor.

Let's refine the descriptions.

**Key Generation**:
$(K_E, K_M) \leftarrow (\text{KGen}_E, \text{KGen}_M)(1^\lambda)$, $K \leftarrow (K_E, K_M)$.

**1. Encrypt-then-MAC (EtM)**
- Encryption:
  $c \leftarrow \text{Enc}_{K_E}(m)$
  $t \leftarrow \text{Tag}_{K_M}(c)$
  Output $(c, t)$
- Decryption:
  Given $(c, t)$:
  If $\text{Vfy}_{K_M}(c, t) = \text{fail}$, return $\bot$
  $m \leftarrow \text{Dec}_{K_E}(c)$
  Return $m$
- Note: EtM is the safest and is provably secure if Enc is IND-CPA secure and MAC is INT-CTXT secure.

**2. MAC-then-Encrypt (MtE)**
- Encryption:
  $t \leftarrow \text{Tag}_{K_M}(m)$
  $c \leftarrow \text{Enc}_{K_E}(m \| t)$
  Output $c$
- Decryption:
  $(m, t) \leftarrow \text{Dec}_{K_E}(c)$
  If $\text{Vfy}_{K_M}(m, t) = \text{fail}$, return $\bot$
  Return $m$
- Note: MtE can be secure if Enc is CCA-secure or if the MAC is a specific type, but generally it's safer to use EtM. Actually, MtE is CCA-secure if Enc is a stream cipher and MAC is unforgeable, but for general encryption, EtM is preferred. I'll just describe it rigorously.

**3. Encrypt-and-MAC (E&M)**
- Encryption:
  $c \leftarrow \text{Enc}_{K_E}(m)$
  $t \leftarrow \text{Tag}_{K_M}(m)$
  Output $(c, t)$
- Decryption:
  $m \leftarrow \text{Dec}_{K_E}(c)$
  If $\text{Vfy}_{K_M}(m, t) = \text{fail}$, return $\bot$
  Return $m$
- Note: E&M can leak information about the plaintext through the MAC tag if the MAC is not a random oracle or if the encryption doesn't perfectly hide the plaintext. It's generally not recommended for general AE unless the MAC is a PRF on a separate key and the encryption is a stream cipher, but formally it's just the parallel composition.

I will write this out clearly in Markdown, using LaTeX for math and pseudocode blocks.
I should ensure the notation matches the prompt: $(\text{KGen}_E, \text{Enc}, \text{Dec})$ and $(\text{KGen}_M, \text{Tag}, \text{Vfy})$.

Let's draft the response carefully.

Title: # Question B: Generic Compositions for Authenticated Encryption

The composed Authenticated Encryption (AE) scheme $\Pi_{AE}$ uses independent keys for encryption and MAC: $K = (K_E, K_M) \leftarrow (\text{KGen}_E, \text{KGen}_M)(1^\lambda)$. The three standard generic compositions are defined as follows:

## 1. Encrypt-then-MAC (EtM)
In this composition, the encryption scheme is applied first, and the MAC is computed over the resulting ciphertext.

- **Encryption Algorithm** $\text{AE.Enc}_K(m)$:
  1. Compute the ciphertext $c \leftarrow \text{Enc}_{K_E}(m)$.
  2. Compute the MAC tag $t \leftarrow \text{Tag}_{K_M}(c)$.
  3. Return the ciphertext $C = (c, t)$.

- **Decryption Algorithm** $\text{AE.Dec}_K(C)$:
  1. Parse $C$ as $(c, t)$.
  2. Verify the tag by computing $b \leftarrow \text{Vfy}_{K_M}(c, t)$.
  3. If $b = \text{fail}$, return $\bot$.
  4. Otherwise, compute the plaintext $m \leftarrow \text{Dec}_{K_E}(c)$ and return $m$.

*Rigorous Note:* EtM is the most secure composition. It achieves IND-CPA and INT-CTXT security provided that $\text{Enc}$ is IND-CPA secure and $\text{Tag}/\text{Vfy}$ is INT-CTXT secure. The verifier rejects invalid ciphertexts before decryption, preventing padding oracle attacks.

## 2. MAC-then-Encrypt (MtE)
In this composition, the MAC is computed over the plaintext, and then the concatenation of the plaintext and the tag is encrypted.

- **Encryption Algorithm** $\text{AE.Enc}_K(m)$:
  1. Compute the MAC tag $t \leftarrow \text{Tag}_{K_M}(m)$.
  2. Concatenate $m' = m \| t$.
  3. Encrypt the pair $c \leftarrow \text{Enc}_{K_E}(m')$.
  4. Return $c$.

- **Decryption Algorithm** $\text{AE.Dec}_K(c)$:
  1. Decrypt to recover the pair $(m, t) \leftarrow \text{Dec}_{K_E}(c)$.
  2. Verify the tag by computing $b \leftarrow \text{Vfy}_{K_M}(m, t)$.
  3. If $b = \text{fail}$, return $\bot$.
  4. Otherwise, return $m$.

*Rigorous Note:* MtE can be insecure if the encryption scheme is malleable, as an adversary could modify $c$ to produce a modified $(m', t')$ that decrypts successfully, even if $t'$ is invalid (unless the decryption algorithm handles length/format errors strictly before MAC verification). It is generally secure only when $\text{Enc}$ is CCA-secure or if specific structural properties hold (e.g., $\text{Enc}$ is a stream cipher and the tag is appended in a way that prevents truncation attacks).

## 3. Encrypt-and-MAC (E&M)
In this composition, both the encryption and the MAC are computed independently over the plaintext, and both outputs are transmitted together.

- **Encryption Algorithm** $\text{AE.Enc}_K(m)$:
  1. Compute the ciphertext $c \leftarrow \text{Enc}_{K_E}(m)$.
  2. Compute the MAC tag $t \leftarrow \text{Tag}_{K_M}(m)$.
  3. Return the ciphertext $C = (c, t)$.

- **Decryption Algorithm** $\text{AE.Dec}_K(C)$:
  1. Parse $C$ as $(c, t)$.
  2. Decrypt the ciphertext to recover $m \leftarrow \text{Dec}_{K_E}(c)$.
  3. Verify the tag by computing $b \leftarrow \text{Vfy}_{K_M}(m, t)$.
  4. If $b = \text{fail}$, return $\bot$.
  5. Otherwise, return $m$.

*Rigorous Note:* E&M is generally considered insecure for general-purpose AE. Because the MAC is computed on the plaintext, a secure MAC might leak partial information about $m$ to an adversary (violating IND-CPA) if the encryption scheme does not provide perfect secrecy or if the MAC is not a random oracle. Furthermore, it decrypts before verifying, leaving it vulnerable to attacks if the MAC fails to authenticate the ciphertext integrity against chosen-ciphertext attacks.

This covers the definitions rigorously with the requested notation. I will format it exactly as requested.
Check constraints: "Write your complete answer to `/app/answers/B.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded."
I will output the Markdown content directly.
I'll make sure the pseudocode is clear and uses the exact algorithm names provided: `KGen_E`, `Enc`, `Dec`, `KGen_M`, `Tag`, `Vfy`.
Everything looks solid.
Proceeding. 
One minor point: sometimes E&M is defined with the tag computed on the ciphertext in some texts, but the standard "Encrypt-and-MAC" (parallel composition) computes both on the message. I'll stick to computing both on $m$ as it's the classic "E&M" parallel composition. EtM is sequential on ciphertext, MtE is sequential on plaintext. E&M is parallel on plaintext. This is standard in crypto textbooks (e.g., Katz-Lindell).

Final check of the text to ensure it matches the prompt's request for rigorous reasoning. I added brief security notes which are appropriate for a 6-point question asking to "describe" compositions, as describing the structural differences and their cryptographic implications demonstrates rigorous understanding. I will keep them concise.
Ready. 
Output matches the drafted response. 
Proceeds. 
[Output Generation] -> *Self-Correction/Refinement during thought*: 
Wait, the prompt says "describe each of these options." I should focus primarily on the algorithmic description, but the security reasoning adds the required "rigorous reasoning". I'll ensure the algorithmic steps are the main focus.
I will structure it clearly.
All good. 
Output matches the response. 
Proceeds. 
[Output Generation]
