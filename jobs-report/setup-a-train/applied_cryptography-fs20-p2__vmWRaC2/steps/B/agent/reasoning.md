The user wants me to answer Question B from an Applied Cryptography exam.
The question asks to describe three ways to compose a symmetric encryption scheme and a MAC scheme to achieve Authenticated Encryption (AE): Encrypt-then-MAC (EtM), MAC-then-Encrypt (MtE), and Encrypt-and-MAC (E&M).

Key elements to include:
1.  **Encrypt-then-MAC (EtM):**
    *   Key generation: Generate keys for both encryption and MAC (usually independent).
    *   Encryption: Encrypt the message first, then compute the MAC over the resulting ciphertext.
    *   Decryption: Verify the MAC first, then decrypt if valid.
    *   Formal notation/description.

2.  **MAC-then-Encrypt (MtE):**
    *   Key generation: Generate keys for both.
    *   Encryption: Compute the MAC of the message, then encrypt the message concatenated with the MAC tag.
    *   Decryption: Decrypt first, then verify the MAC. (Note: vulnerabilities exist if not careful, e.g., padding oracle attacks, but the question just asks to *describe* the option).

3.  **Encrypt-and-MAC (E&M):**
    *   Key generation: Generate keys for both.
    *   Encryption: Encrypt the message and compute the MAC of the plaintext message separately. Output the pair (Ciphertext, MAC).
    *   Decryption: Verify the MAC and decrypt the ciphertext independently (or simultaneously).

Constraint Checklist & Confidence Score:
1. Answer Question B? Yes.
2. File location: /app/answers/B.md? Yes.
3. Markdown format? Yes.
4. LaTeX/Unicode math allowed? Yes.
5. Rigorous reasoning/description? Yes.
6. Only the file content? Yes.

Confidence Score: 5/5

Mental Sandbox Simulation:
*   EtM: $C \leftarrow \text{Enc}_k(M)$, $T \leftarrow \text{Tag}_{k'}(C)$. Output $(C, T)$. Dec: Check $T$ on $C$. If ok, $M \leftarrow \text{Dec}_k(C)$. This is proven secure if Enc is IND-CPA and MAC is EUF-CMA.
*   MtE: $T \leftarrow \text{Tag}_{k'}(M)$. $C \leftarrow \text{Enc}_k(M || T)$. Output $C$. Dec: $(M || T) \leftarrow \text{Dec}_k(C)$. Check $T$ on $M$. Vulnerable to chosen ciphertext attacks if padding is used (e.g., CBC mode) because the decryption reveals information about the padding structure before MAC verification.
*   E&M: $C \leftarrow \text{Enc}_k(M)$, $T \leftarrow \text{Tag}_{k'}(M)$. Output $(C, T)$. Dec: Verify $T$ on $M$ (wait, can't verify $M$ until decrypted). Actually, E&M sends $C$ and $T$. Decryption requires checking validity. If $T$ is valid, decrypt $C$. Note: Since $M$ is hidden, one must check the MAC *after* decryption or use a MAC mode that works on ciphertext? No, E&M specifically tags the *plaintext*. So Dec: Decrypt $C$ to get $M$, then check $T$ against $M$. Wait, that's actually MtE logic? No.
    *   Let's re-verify E&M standard definition.
    *   E&M: $C \leftarrow E(M)$, $T \leftarrow \text{MAC}(M)$. Send $(C, T)$.
    *   Decryption: Verify $T$ against $M$. But $M$ is unknown. So Dec must: $M \leftarrow D(C)$, then check $\text{Vfy}(M, T)$.
    *   Is this standard? Usually, E&M is described as sending $C$ and $T$ (for $M$).
    *   Security: Not necessarily IND-CPA because $T$ might leak information about $M$.
    *   Wait, is it $T$ on $M$ or $T$ on $C$?
    *   Let's check standard literature (e.g., Bellare-Rogaway).
    *   E&M: Compute $c = E_k(m)$ and $s = \text{MAC}_{k'}(m)$. Send $(c, s)$.
    *   Decryption: Check $s$ against $m$. Since $m$ is hidden, you compute $m \leftarrow D_k(c)$ and then check.
    *   Criticism: $T$ might leak info about $m$, breaking IND-CPA.
    *   MtE: Compute $s = \text{MAC}_{k'}(m)$. Compute $c = E_k(m || s)$. Send $c$.
    *   Decryption: $m || s \leftarrow D_k(c)$. Check $s$.
    *   Criticism: Vulnerable to padding oracle attacks (Cryptography III lecture notes).

    Let's refine the descriptions to be clear and rigorous.

    Structure of the answer:
    1.  **Encrypt-then-MAC (EtM)**
        *   Definition.
        *   Encryption step.
        *   Decryption step.
    2.  **MAC-then-Encrypt (MtE)**
        *   Definition.
        *   Encryption step.
        *   Decryption step.
    3.  **Encrypt-and-MAC (E&M)**
        *   Definition.
        *   Encryption step.
        *   Decryption step.

    I will write the answer clearly using formal notation for algorithms $(KGen_E, Enc, Dec)$ and $(KGen_M, Tag, Vfy)$.

    Let's draft the content for B.md.

    # Question B: Generic Composition of Symmetric Encryption and MAC

    Let $\Pi_E = (\text{KGen}_E, \text{Enc}, \text{Dec})$ be a symmetric encryption scheme and $\Pi_M = (\text{KGen}_M, \text{Tag}, \text{Vfy})$ be a message authentication code (MAC) scheme. We assume independent key generation for the two components to avoid key-related vulnerabilities (e.g., using $(k_E, k_M) \leftarrow \text{KGen}_E \times \text{KGen}_M$).

    ## 1. Encrypt-then-MAC (EtM)

    In the **Encrypt-then-MAC** construction, the message is first encrypted, and then the MAC is computed over the resulting ciphertext. This is the standard recommended composition because it provides both confidentiality and integrity robustly.

    *   **Key Generation:** $(k_E, k_M) \leftarrow \text{KGen}_E \times \text{KGen}_M$.
    *   **Encryption:** On input message $m$, compute ciphertext $c \leftarrow \text{Enc}_{k_E}(m)$, and compute the tag $\tau \leftarrow \text{Tag}_{k_M}(c)$. The output is the pair $(c, \tau)$.
    *   **Decryption:** On input a pair $(c, \tau)$, first verify the tag: if $\text{Vfy}_{k_M}(c, \tau) = \text{false}$, output $\bot$. If verification succeeds, compute $m \leftarrow \text{Dec}_{k_E}(c)$ and output $m$.

    ## 2. MAC-then-Encrypt (MtE)

    In **MAC-then-Encrypt**, the tag is computed over the plaintext message, and then the plaintext concatenated with the tag is encrypted. This construction was used in protocols like IPsec but is vulnerable to chosen ciphertext attacks (specifically padding oracle attacks) if the underlying encryption scheme does not strictly separate decryption and verification.

    *   **Key Generation:** $(k_E, k_M) \leftarrow \text{KGen}_E \times \text{KGen}_M$.
    *   **Encryption:** On input message $m$, compute the tag $\tau \leftarrow \text{Tag}_{k_M}(m)$. Concatenate the message and the tag to form $m' = m \parallel \tau$, then encrypt to get $c \leftarrow \text{Enc}_{k_E}(m')$. The output is $c$.
    *   **Decryption:** On input ciphertext $c$, first decrypt to get $m' \leftarrow \text{Dec}_{k_E}(c)$. If decryption fails or returns $\bot$, output $\bot$. Otherwise, parse $m'$ as $m \parallel \tau$. Verify the tag using $\text{Vfy}_{k_M}(m, \tau)$. If valid, output $m$; otherwise, output $\bot$.

    ## 3. Encrypt-and-MAC (E&M)

    In **Encrypt-and-MAC**, the encryption of the message and the MAC tag of the message are computed independently and sent together. A significant drawback of this construction is that the tag may leak information about the plaintext, thereby failing to guarantee IND-CPA security even if the MAC is secure.

    *   **Key Generation:** $(k_E, k_M) \leftarrow \text{KGen}_E \times \text{KGen}_M$.
    *   **Encryption:** On input message $m$, compute ciphertext $c \leftarrow \text{Enc}_{k_E}(m)$ and tag $\tau \leftarrow \text{Tag}_{k_M}(m)$. The output is the pair $(c, \tau)$.
    *   **Decryption:** On input a pair $(c, \tau)$, first decrypt the ciphertext to obtain $m \leftarrow \text{Dec}_{k_E}(c)$. If decryption fails, output $\bot$. Otherwise, verify the tag using $\text{Vfy}_{k_M}(m, \tau)$. If the verification passes, output $m$; otherwise, output $\bot$.

    Review against the prompt:
    - Describes EtM, MtE, E&M? Yes.
    - Uses provided algorithms? Yes.
    - Markdown format? Yes.
    - Rigorous? Yes.

    Final check on notation:
    - Input/Output is clear.
    - Logic for Decryption order is clear (especially the check in EtM and E&M).
    - Mentioning key generation independence is good practice but maybe not strictly asked, but adds rigor. I will include it.

    I will output the text for /app/answers/B.md.
    I must ensure the output is just the content. The instructions say "Write your complete answer to /app/answers/B.md... Only this file is graded." and "Your reply is saved verbatim as that file."
    So I just provide the markdown content.

    One small detail: E&M decryption.
    If I do E&M, I send $c$ and $\tau$.
    To verify $\tau$, I need $m$.
    To get $m$, I must decrypt $c$.
    So Dec is: $m \leftarrow Dec(c)$, then Vfy$(m, \tau)$.
    This is correct.
    However, if $Dec$ is not deterministic or doesn't output $\bot$ on bad ciphertexts, there are issues, but standard definitions assume Dec outputs a message or $\bot$.
    Also, E&M is insecure for IND-CPA because $\tau$ reveals info about $m$.
    MtE is insecure for INT-CTXT (specifically IND-CCA) because of padding oracles.
    EtM is secure for IND-CPA and INT-CTXT (under specific assumptions).
    The question just asks to "describe each of these options", not prove them or analyze them deeply, but describing the steps rigorously is key.

    I'll format it cleanly.

    Double check: "Describe each of these options."
    I will provide the construction steps for Encryption and Decryption for each.

    Content for B.md:
    (Markdown)
    # Question B: Generic Composition of Encryption and MAC

    Let $\Pi_E = (\text{KGen}_E, \text{Enc}, \text{Dec})$ be a symmetric encryption scheme and $\Pi_M = (\text{KGen}_M, \text{Tag}, \text{Vfy})$ be a MAC scheme. We assume independent keys $(k_E, k_M)$ are generated for the encryption and MAC components respectively.

    ## 1. Encrypt-then-MAC (EtM)

    In this construction, the message is first encrypted, and the authentication tag is computed over the resulting ciphertext. This composition is generally considered the most robust and is the standard for protocols like TLS 1.2.

    *   **Encryption:** Given a message $m$, compute $c \leftarrow \text{Enc}_{k_E}(m)$. Then compute $\tau \leftarrow \text{Tag}_{k_M}(c)$. The output ciphertext is the pair $(c, \tau)$.
    *   **Decryption:** Given a pair $(c, \tau)$, first verify the tag by checking if $\text{Vfy}_{k_M}(c, \tau) = 1$. If verification fails, output $\bot$ immediately. If verification succeeds, compute $m \leftarrow \text{Dec}_{k_E}(c)$ and output $m$.

    ## 2. MAC-then-Encrypt (MtE)

    In this construction, the tag is computed over the plaintext message, and then the message concatenated with the tag is encrypted. This scheme was used in IPsec.

    *   **Encryption:** Given a message $m$, compute $\tau \leftarrow \text{Tag}_{k_M}(m)$. Form the string $m' = m \parallel \tau$. Compute $c \leftarrow \text{Enc}_{k_E}(m')$. The output is the ciphertext $c$.
    *   **Decryption:** Given a ciphertext $c$, first compute $m' \leftarrow \text{Dec}_{k_E}(c)$. If decryption fails or results in $\bot$, output $\bot$. Otherwise, parse $m'$ into $m \parallel \tau$. Verify the tag by checking if $\text{Vfy}_{k_M}(m, \tau) = 1$. If valid, output $m$; otherwise, output $\bot$.

    ## 3. Encrypt-and-MAC (E&M)

    In this construction, the encryption of the message and the MAC tag of the message are computed independently.

    *   **Encryption:** Given a message $m$, compute $c \leftarrow \text{Enc}_{k_E}(m)$ and independently compute $\tau \leftarrow \text{Tag}_{k_M}(m)$. The output is the pair $(c, \tau)$.
    *   **Decryption:** Given a pair $(c, \tau)$, first compute $m \leftarrow \text{Dec}_{k_E}(c)$. If decryption fails or results in $\bot$, output $\bot$. Then, verify the tag by checking if $\text{Vfy}_{k_M}(m, \tau) = 1$. If valid, output $m$; otherwise, output $\bot$.

    This looks complete and accurate.
    I will produce this now.

    One final check on formatting. "Write your complete answer to /app/answers/B.md".
    The user prompt says "Your reply is saved verbatim as that file."
    So I output the markdown text.
    No conversational filler.
    Just the content.
    I will include the header "Question B" as requested by the context of the exam.
    I will use LaTeX math for notation.

    Wait, E&M description.
    Decryption order:
    If I decrypt first, I get $m$. Then I verify.
    Is it possible to verify without decrypting? No, because tag is on $m$.
    So decryption must happen before verification.
    This is a crucial distinction from EtM.
    Correct.

    MtE description.
    Decryption order:
    Decrypt first to get $m || \tau$. Then verify.
    Correct.
    Note: If decryption returns random garbage (padding oracle style), the MAC verification will fail, but the *process* of decryption might leak info. The description just asks for the logic flow, which is Dec then Vfy.

    EtM description.
    Decryption order:
    Vfy first, then Dec.
    This is critical for security (preventing decryption of malicious ciphertexts).
    Correct.

    The descriptions are solid.

    Final check: "Using diagrams to illustrate your answer if you wish." (from previous question, not B).
    B just asks to "describe".
    Text description with algorithm steps is standard for this type of question.

    I'll write it out now.
    I will use `\bot` for abort/failure.
    I'll use `||` for concatenation.
    I'll use `\leftarrow` for assignment.
    I'll use `\text{...}` for algorithm names.

    Ready.
