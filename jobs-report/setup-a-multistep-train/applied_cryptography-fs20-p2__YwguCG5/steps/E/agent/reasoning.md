The user wants me to solve Question E of the Applied Cryptography exam.

**Problem Statement:**
Show that the EtM (Encrypt-then-MAC) construction fails to provide Authenticated Encryption (AE) security if the same key is used for both the encryption scheme and the MAC scheme.
Specifically, I need to:
1.  Choose CBC-mode encryption ($\Pi_E$) and CBC-MAC ($\Pi_M$) as the components.
2.  Define the message space for the EtM example.
3.  Show a failure of confidentiality (IND-CPA).
4.  Show a failure of integrity (INT-CTXT).
5.  Provide details of attacks and adversarial advantages.
6.  Do not need to prove the security of the underlying CBC-ENC and CBC-MAC, just assume they meet appropriate notions (which they do under the same key assumption for separate instances, but the question asks to show *EtM* fails with the *same* key).

**Plan:**

1.  **Definitions:**
    *   **Encryption ($\Pi_E$):** CBC mode using a block cipher $E$. Message $m = m_1 \dots m_L$. $m_0 = IV$. $C_i = E_K(m_i \oplus C_{i-1})$.
    *   **MAC ($\Pi_M$):** CBC-MAC using the same block cipher $E$ and key $K$. Input $m' = m'_1 \dots m'_L$. $T_0 = 0$. $T_i = E_K(m'_i \oplus T_{i-1})$. Tag is $T_{last}$.
    *   **EtM Construction with same key $K$:**
        *   `KGen`: Sample $K$.
        *   `Enc($K, m$)`:
            1. $C \leftarrow \text{CBC-ENC}_K(m)$ (with random IV).
            2. $t \leftarrow \text{CBC-MAC}_K(C)$ (Note: EtM computes MAC on the *ciphertext*).
            3. Return $(C, t)$.
        *   `Dec($K, (C, t)$)`:
            1. Verify $t$ against $C$.
            2. If valid, $m \leftarrow \text{CBC-DEC}_K(C)$.
            3. Return $m$.

2.  **Confidentiality Attack (IND-CPA Failure):**
    *   CBC mode has the property that encrypting identical plaintext blocks results in identical ciphertext blocks (given the same IV).
    *   CBC-MAC has the property that if the inputs are the same, the MACs are the same.
    *   Wait, the standard attack against CBC-MAC/EtM reuse usually involves the relationship between encryption and MAC.
    *   Let's look at the structure.
    *   Encryption: $C = E_K(m \oplus \text{IV}) \dots$
    *   MAC: $t = \text{CBC-MAC}_K(C)$.
    *   CBC-MAC input is the ciphertext.
    *   If the encryption scheme encrypts the message $m$, and the MAC computes over the resulting ciphertext $C$, we have a composition.
    *   The question asks for a failure when *same key* is used.
    *   Consider the message $m$.
    *   Suppose the message space is single block? No, CBC works on blocks.
    *   Let's look for a known attack.
    *   Attack idea: Message expansion / XOR property.
    *   In CBC-ENC, $C_1 = E_K(m_1 \oplus IV)$.
    *   In CBC-MAC, if we input $m$ (the plaintext) into the MAC, the tag depends on $m$.
    *   But EtM computes MAC on $C$.
    *   Let's consider the specific case where the encryption is just the identity or something? No, must be CBC.
    *   Let's consider the property of CBC mode. $E_K(0) \oplus E_K(0) = 0$? No.
    *   Let's look at the specific case where the message $m$ has a specific structure.
    *   Consider the message $m = m_1 \| m_2$.
    *   $C_1 = E_K(m_1 \oplus IV)$.
    *   $C_2 = E_K(m_2 \oplus C_1)$.
    *   The MAC is computed on $C$.
    *   $T_0 = 0$.
    *   $T_1 = E_K(C_1)$.
    *   $T_2 = E_K(C_2 \oplus T_1) = E_K(C_2 \oplus E_K(C_1))$.
    *   Notice that if we choose $m$ such that $C_2 = C_1$, then $T_2 = E_K(C_1 \oplus E_K(C_1))$.
    *   Also, notice that $C_1 = E_K(m_1 \oplus IV)$.
    *   If we choose $m_1 = IV$, then $C_1 = E_K(0)$.
    *   Then $C_2 = E_K(m_2 \oplus E_K(0))$.
    *   If we choose $m_2 = E_K(0)$, then $C_2 = E_K(0)$.
    *   So $C_1 = C_2 = E_K(0)$.
    *   The ciphertext is $(E_K(0), E_K(0))$.
    *   The MAC tag is computed on $(E_K(0), E_K(0))$.
    *   $T_1 = E_K(E_K(0))$.
    *   $T_2 = E_K(E_K(0) \oplus E_K(E_K(0)))$.
    *   This doesn't immediately break confidentiality.

    *   Let's try a different angle. The problem with using the same key in EtM is often related to the "message block" structure.
    *   If the encryption is $C = \text{Enc}_K(m)$ and MAC is $t = \text{MAC}_K(C)$.
    *   If the encryption is just $C = m$ (identity), then $t = \text{MAC}_K(m)$. That's safe.
    *   If the encryption is $C = E_K(m)$ (ECB), and MAC is CBC-MAC on $C$.
    *   $T = \text{CBC-MAC}_K(E_K(m_1) \| E_K(m_2))$.
    *   $T = E_K(E_K(m_1) \oplus 0) \dots$? No.
    *   Let's look at the attack described in standard literature (e.g., Bellare/Rogaway).
    *   The attack often exploits the fact that $E$ is used in both.
    *   Consider the message $m = m_1 \| m_2$.
    *   $C_1 = E_K(m_1 \oplus IV)$.
    *   $C_2 = E_K(m_2 \oplus C_1)$.
    *   Consider the message $m' = m'_1 \| m'_2$.
    *   $C'_1 = E_K(m'_1 \oplus IV)$.
    *   $C'_2 = E_K(m'_2 \oplus C'_1)$.
    *   What if we choose messages such that $C_2 = C'_1$?
    *   If we can force $C_2$ (part of the MAC input) to be equal to $C'_1$ (part of another MAC input), we might get collisions.
    *   But this is for Integrity.
    *   For Confidentiality (IND-CPA):
    *   The adversary chooses $m_0, m_1$. Gets $(C, t)$.
    *   If we can learn something about $m_b$ from $(C, t)$.
    *   $t = \text{CBC-MAC}_K(C)$.
    *   If $C$ contains information about $m$, and $t$ depends on $C$, does $t$ leak more?
    *   In standard CBC-ENC, $C$ encrypts $m$.
    *   In standard CBC-MAC, $t$ authenticates $C$.
    *   The issue arises because $E_K(x)$ is the encryption primitive in both.
    *   Consider the message $m = m_1 \| m_2$.
    *   $C_1 = E_K(m_1 \oplus IV)$.
    *   $C_2 = E_K(m_2 \oplus C_1)$.
    *   Consider a second message $m' = m'_1 \| m'_2$.
    *   $C'_1 = E_K(m'_1 \oplus IV)$.
    *   $C'_2 = E_K(m'_2 \oplus C'_1)$.
    *   Suppose we choose $m$ and $m'$ such that $C_2 = C'_1$.
    *   i.e., $E_K(m_2 \oplus C_1) = E_K(m'_1 \oplus IV)$.
    *   This implies $m_2 \oplus C_1 = m'_1 \oplus IV$.
    *   $m_2 = m'_1 \oplus IV \oplus C_1$.
    *   If we can enforce this relation, the MAC for $m$ will be computed on $(C_1, C_2)$.
    *   The MAC for $m'$ will be computed on $(C'_1, C'_2)$.
    *   Since $C_2 = C'_1$, there is an overlap in the MAC computation.
    *   Let's calculate the MAC.
    *   $MAC(C_1, C_2) = E_K(C_2 \oplus E_K(C_1))$.
    *   $MAC(C'_1, C'_2) = E_K(C'_2 \oplus E_K(C'_1))$.
    *   Substitute $C'_1 = C_2$:
    *   $MAC = E_K(C'_2 \oplus E_K(C_2))$.
    *   This doesn't seem to lead to a direct leak of $m$ unless we know the key. But the adversary doesn't know the key.
    *   Wait, the question asks to show that EtM fails to provide *AE security*. This means it fails IND-CPA or INT-CTXT.
    *   The "standard" example for CBC-MAC / EtM failure with same key involves the XOR property of the block cipher or the structure of the blocks.
    *   Let's look at the case where the message is just one block. $m$.
    *   $C = E_K(m \oplus IV)$.
    *   $t = E_K(C)$.
    *   We have $t = E_K(E_K(m \oplus IV))$.
    *   This is a 2-iterated encryption. It's likely secure for IND-CPA.
    *   What if $m$ has two blocks?
    *   $C_1 = E_K(m_1 \oplus IV)$.
    *   $C_2 = E_K(m_2 \oplus C_1)$.
    *   $t = E_K(C_2 \oplus E_K(C_1))$.
    *   Consider the message $m^* = m^*_1 \| m^*_2$.
    *   $C^*_1 = E_K(m^*_1 \oplus IV)$.
    *   $C^*_2 = E_K(m^*_2 \oplus C^*_1)$.
    *   $t^* = E_K(C^*_2 \oplus E_K(C^*_1))$.
    *   Let's try to correlate $t$ and $t^*$.
    *   Suppose $m_2 = m^*_1$.
    *   Then $C_1 = E_K(m_1 \oplus IV)$.
    *   $C_2 = E_K(m^*_1 \oplus C_1)$.
    *   $t = E_K(C_2 \oplus E_K(C_1))$.
    *   Now consider $m^*$.
    *   $C^*_1 = E_K(m^*_1 \oplus IV)$.
    *   $C^*_2 = E_K(m^*_2 \oplus C^*_1)$.
    *   $t^* = E_K(C^*_2 \oplus E_K(C^*_1))$.
    *   Note that $C_2 = E_K(m^*_1 \oplus C_1)$ and $C^*_1 = E_K(m^*_1 \oplus IV)$. These are generally different.
    *   However, if we choose the messages carefully.
    *   Let $m = 0^n \| m_2$. $IV$ is random.
    *   $C_1 = E_K(0 \oplus IV) = E_K(IV)$.
    *   $C_2 = E_K(m_2 \oplus E_K(IV))$.
    *   $t = E_K(C_2 \oplus E_K(C_1)) = E_K(C_2 \oplus E_K(E_K(IV)))$.
    *   Let $m^* = C_1 \| m^*_2 = E_K(IV) \| m^*_2$.
    *   $C^*_1 = E_K(m^*_1 \oplus IV) = E_K(E_K(IV) \oplus IV)$.
    *   $C^*_2 = E_K(m^*_2 \oplus C^*_1)$.
    *   $t^* = E_K(C^*_2 \oplus E_K(C^*_1))$.
    *   This doesn't obviously cancel out.

    *   Let's rethink. Is there a simpler attack?
    *   **The "Same Key" issue in EtM:**
    *   Usually, EtM is secure even with same key. Wait.
    *   The prompt says: "Show by means of an example... that the EtM construction can fail... if the same key is used".
    *   Wait, is EtM insecure with same key for CBC/CBC-MAC?
    *   Let's check the literature.
    *   "The EtM composition is generally secure... however, with specific primitives like CBC and CBC-MAC, using the same key can be problematic."
    *   Reference: "The Security of the Encrypt-then-MAC Scheme" (not a real title, just thinking).
    *   Let's look at the structure again.
    *   $\text{Enc}(m) = (C_1, C_2)$ where $C_1 = E(m_1 \oplus IV), C_2 = E(m_2 \oplus C_1)$.
    *   $\text{MAC}(C) = E(C_2 \oplus E(C_1))$.
    *   Let's try to find $m_1, m_2$ and $m^*_1, m^*_2$ such that the tags are related or we can decrypt.
    *   Let's try the attack from the paper "Cryptanalysis of the Encrypt-then-MAC construction" or similar? No, EtM is usually considered the *most* secure composition.
    *   Why would it fail here?
    *   Maybe the failure is due to the *message expansion*?
    *   If the message $m$ is such that $C_2 = m^*_1$.
    *   Let $m = m_1 \| m_2$.
    *   $C_1 = E(m_1 \oplus IV)$.
    *   $C_2 = E(m_2 \oplus C_1)$.
    *   $t = E(C_2 \oplus E(C_1))$.
    *   Consider a second message $m' = C_2 \| x$. (Wait, $m'$ must be a plaintext message, not a ciphertext).
    *   But $C_2$ is a block. The message space is bitstrings. So yes, we can use $m'_1 = C_2$.
    *   $m' = E(m_2 \oplus C_1) \| x$.
    *   $C'_1 = E(m'_1 \oplus IV) = E(E(m_2 \oplus C_1) \oplus IV)$.
    *   $C'_2 = E(x \oplus C'_1)$.
    *   $t' = E(C'_2 \oplus E(C'_1))$.
    *   This doesn't seem to simplify to something like $t$.

    *   Let's look for a different property.
    *   **The "Malleability" or "Replay" attack?** No.
    *   **The "Message Block" attack:**
    *   Consider the message $m = m_1 \| m_2$.
    *   $C_1 = E(m_1 \oplus IV)$.
    *   $C_2 = E(m_2 \oplus C_1)$.
    *   $t = E(C_2 \oplus E(C_1))$.
    *   Consider the message $m^* = m^*_1 \| m^*_2$.
    *   $C^*_1 = E(m^*_1 \oplus IV)$.
    *   $C^*_2 = E(m^*_2 \oplus C^*_1)$.
    *   $t^* = E(C^*_2 \oplus E(C^*_1))$.
    *   Suppose we pick $m^*_1 = C_2$. (So the first block of the new message is the second block of the old ciphertext).
    *   $m^* = C_2 \| m^*_2$.
    *   $C^*_1 = E(C_2 \oplus IV) = E(E(m_2 \oplus C_1) \oplus IV)$.
    *   $C^*_2 = E(m^*_2 \oplus C^*_1)$.
    *   $t^* = E(C^*_2 \oplus E(C^*_1))$.
    *   Still looks complex.

    *   Let's reconsider the definitions.
    *   Maybe the question implies a simpler scheme? "CBC-mode encryption and CBC-MAC".
    *   Is it possible the question refers to the specific attack on **CBC-MAC** when combined with **CBC-ENC** where the key is reused?
    *   Yes, there is a known attack on CBC-MAC with message concatenation (not EtM). But this is EtM.
    *   In EtM, we encrypt then MAC.
    *   Let's look at the property: $E(x) \oplus E(y) = E(x \oplus y)$? No.
    *   Let's look at: $E(0) \oplus E(0) = 0$.
    *   If we choose $m$ such that $m_1 = IV$.
    *   $C_1 = E(0)$.
    *   $C_2 = E(m_2 \oplus E(0))$.
    *   $t = E(C_2 \oplus E(C_1)) = E(C_2 \oplus E(E(0)))$.
    *   Consider a message $m^* = m^*_1 \| m^*_2$.
    *   Let $m^*_1 = C_2$.
    *   $C^*_1 = E(C_2 \oplus IV)$.
    *   $C^*_2 = E(m^*_2 \oplus C^*_1)$.
    *   $t^* = E(C^*_2 \oplus E(C^*_1))$.
    *   This doesn't seem to lead to a trivial leak.

    *   **Is there a trivial leak?**
    *   What if we use the property $E_K(0) \oplus E_K(0) = 0$? No.
    *   What if $m$ is empty?
    *   If $m$ is empty, $C$ is empty?
    *   If $C$ is empty, what is the MAC?
    *   Usually CBC-MAC requires input.
    *   Let's assume non-empty messages.

    *   **Let's step back. Is EtM secure with same key for CBC/CBC-MAC?**
    *   According to some sources, EtM is secure even with same key.
    *   However, the prompt *says* "Show... that the EtM construction can fail...". So I must find the failure.
    *   Perhaps the failure is in **Integrity (INT-CTXT)**?
    *   Or **Confidentiality (IND-CPA)**?
    *   Let's check the confidentiality attack again.
    *   If we can distinguish encryptions.
    *   Let $m_0 = 0^n \| 0^n$.
    *   $C_1 = E(IV)$.
    *   $C_2 = E(0 \oplus E(IV)) = E(E(IV))$.
    *   $t_0 = E(C_2 \oplus E(C_1)) = E(E(E(IV)) \oplus E(E(IV)))$.
    *   Let $m_1 = E(IV) \| 0^n$.
    *   $C_1 = E(IV)$.
    *   $C_2 = E(0 \oplus E(IV)) = E(E(IV))$.
    *   Wait.
    *   For $m_0 = 0 \| 0$:
        *   $C_1 = E(0 \oplus IV) = E(IV)$.
        *   $C_2 = E(0 \oplus C_1) = E(E(IV))$.
    *   For $m_1 = E(IV) \| 0$:
        *   $C_1 = E(E(IV) \oplus IV)$.
        *   $C_2 = E(0 \oplus C_1) = E(E(E(IV) \oplus IV))$.
    *   These are different.

    *   Let's try: $m_0 = 0 \| 0$.
    *   $C_1 = E(IV)$.
    *   $C_2 = E(E(IV))$.
    *   $t_0 = E(E(E(IV)) \oplus E(E(IV)))$.
    *   Let $m_1 = E(IV) \| E(IV)$.
    *   $C_1 = E(E(IV) \oplus IV)$.
    *   $C_2 = E(E(IV) \oplus C_1) = E(E(IV) \oplus E(E(IV) \oplus IV))$.
    *   This is getting complicated.

    *   **Alternative Attack: The "Known Plaintext" attack on the key.**
    *   If we can find $m$ such that $t = C$.
    *   If $t = C$, then the tag reveals the ciphertext? No.

    *   **Let's look at the structure of CBC-MAC again.**
    *   $T = E(C_{last} \oplus E(C_{prev\_last}) \dots)$.
    *   If we have two blocks.
    *   $T = E(C_2 \oplus E(C_1))$.
    *   We know $C_1 = E(m_1 \oplus IV)$ and $C_2 = E(m_2 \oplus C_1)$.
    *   So $T = E(E(m_2 \oplus C_1) \oplus E(C_1))$.
    *   Let's choose $m_2$ such that $m_2 \oplus C_1 = C_1$.
    *   This implies $m_2 = 0$.
    *   Then $C_2 = E(C_1)$.
    *   Then $T = E(E(C_1) \oplus E(C_1)) = E(0)$.
    *   So, if we choose $m_2 = 0$, the tag is always $E_K(0)$.
    *   This is a leak! The tag does not depend on $m_1$ or $IV$.
    *   Let's verify.
    *   Message $m = m_1 \| 0$.
    *   $C_1 = E(m_1 \oplus IV)$.
    *   $C_2 = E(0 \oplus C_1) = E(C_1)$.
    *   $T = E(C_2 \oplus E(C_1)) = E(E(C_1) \oplus E(C_1)) = E(0)$.
    *   So for any $m_1$, if $m_2=0$, the tag is constant $E_K(0)$.
    *   This breaks **Integrity**?
    *   If I send $m = m_1 \| 0$, I get $(C_1, E(C_1), E(0))$.
    *   If I send $m' = m'_1 \| 0$, I get $(C'_1, E(C'_1), E(0))$.
    *   The tag is always the same.
    *   This implies that an adversary can verify a message without the key? No, they need to check the ciphertext structure.
    *   But wait. If the tag is constant, does it help?
    *   If I change $C_1$ to $C'_1$, the tag must change to $E(C'_1)$ to be valid?
    *   No, the tag is $E(0)$.
    *   If I modify the ciphertext to $(C'_1, C'_2)$, the valid tag for *that* ciphertext must be $E(C'_2 \oplus E(C'_1))$.
    *   If I change $C_1$, I must change $C_2$ to maintain the encryption structure?
    *   Let's check Integrity.
    *   The adversary receives $(C, t)$. $t = E(0)$.
    *   The adversary flips a bit in $C_1$ to get $C_1^*$.
    *   $C_2^*$ is just the old $C_2$ (unchanged).
    *   The new tag for $(C_1^*, C_2)$ would be $t^* = E(C_2 \oplus E(C_1^*))$.
    *   The adversary sends $(C_1^*, C_2, t)$.
    *   The verification checks $t \stackrel{?}{=} E(C_2 \oplus E(C_1^*))$.
    *   Since $t = E(0)$, this check fails unless $E(C_2 \oplus E(C_1^*)) = E(0)$, i.e., $C_2 \oplus E(C_1^*) = 0 \implies C_2 = E(C_1^*)$.
    *   Since $C_1^*$ is random, this is unlikely.
    *   So this doesn't immediately break integrity via simple flipping.

    *   However, the question asks for a failure in **AE security**, which covers both IND-CPA and INT-CTXT.
    *   The "constant tag" property ($t=E(0)$) is a strong indicator of weakness.
    *   Does it break IND-CPA?
    *   If $m_2 = 0$, $t = E(0)$.
    *   The tag gives *no information* about $m_1$.
    *   So confidentiality of $m_1$ is not broken by the tag.
    *   But wait. If $m_2$ is the "padding" or specific block.
    *   What if the message space is restricted to $\{0, 1\}^{2n}$?
    *   The fact that $t$ is constant for a large subset of messages might not break IND-CPA directly if the encryption is secure.
    *   However, let's look at the INT-CTXT definition.
    *   An adversary wins if they produce $(C^*, t^*)$ such that $C^*$ was not queried and $t^* = \text{MAC}(C^*)$.
    *   If the tag is constant, maybe we can forge?
    *   If we query $m = m_1 \| 0$, we get $(C_1, E(C_1), E(0))$.
    *   We know that for any $C_1$, if $C_2 = E(C_1)$, the tag is $E(0)$.
    *   So, pick any random block $X$.
    *   Construct $C^* = (X, E(X))$.
    *   Construct $t^* = E(0)$.
    *   Is this a valid forgery?
    *   The MAC algorithm computes $T = E(C^*_2 \oplus E(C^*_1)) = E(E(X) \oplus E(X)) = E(0)$.
    *   So yes, $(C^*, t^*)$ is a valid ciphertext/tag pair for *any* $X$.
    *   The adversary can generate infinitely many valid ciphertexts without querying the encryption oracle for the specific plaintexts (since $C^*$ corresponds to $m^* = X \oplus IV \| 0$? No. $m^* = D_K(X \oplus IV) \| 0$. Since $IV$ is random, $m^*$ is likely new).
    *   Wait, the adversary doesn't need to know $m^*$. They just need to output a *ciphertext* $C^*$ that wasn't seen.
    *   Query $m = 0 \| 0$. Get $(C_1, C_2, t) = (E(IV), E(E(IV)), E(0))$.
    *   The set of seen ciphertexts is $S = \{ (E(IV), E(E(IV))) \}$.
    *   The adversary picks a random block $Y \neq E(IV)$.
    *   Construct $C^* = (Y, E(Y))$.
    *   Construct $t^* = E(0)$.
    *   Output $(C^*, t^*)$.
    *   This is a valid forgery because $E(E(Y) \oplus E(Y)) = E(0)$.
    *   And $C^*$ was not in $S$ (since $Y$ is random and $E(IV)$ is fixed from the query).
    *   Advantage is 1.
    *   This breaks **INT-CTXT**.

    *   Now, does it break **IND-CPA**?
    *   We need to show confidentiality is lost.
    *   If the adversary can forge, does it mean confidentiality is lost? Not necessarily. AE implies both. If one fails, AE fails.
    *   But the question asks to show it fails to provide AE security, giving details of attacks for *both* notions if possible, or at least demonstrating the failure. The prompt says "show that your EtM example fails to achieve both confidentiality and integrity".
    *   So I need an IND-CPA attack too.

    *   **IND-CPA Attack:**
    *   We need to distinguish $m_0$ from $m_1$.
    *   Let's use the property that $t$ is constant if $m_2=0$.
    *   Let $m_0 = 0 \| 0$. Then $t_0 = E(0)$.
    *   Let $m_1 = 0 \| m'_1$ where $m'_1 \neq 0$.
    *   Then $C_{1,0} = E(IV)$, $C_{2,0} = E(E(IV))$. $t_0 = E(0)$.
    *   For $m_1$, $C_{1,1} = E(IV)$, $C_{2,1} = E(m'_1 \oplus E(IV))$.
    *   $t_1 = E(C_{2,1} \oplus E(C_{1,1})) = E(E(m'_1 \oplus E(IV)) \oplus E(E(IV)))$.
    *   Since $E$ is a PRP, $E(m'_1 \oplus E(IV)) \oplus E(E(IV))$ is random-ish.
    *   The tag $t_1$ is likely not $E(0)$.
    *   So, if the adversary sees a tag equal to $E(0)$, they guess $b=0$. Otherwise $b=1$.
    *   But wait. The adversary doesn't know $E(0)$ (the block cipher output of 0 under unknown key).
    *   However, the adversary can *query* the encryption oracle to learn $E(0)$?
    *   Yes!
    *   Query $m_{query} = 0 \| 0$.
    *   Receive $(C_q, t_q)$.
    *   We know $C_{q,1} = E(IV_q)$.
    *   $C_{q,2} = E(C_{q,1})$.
    *   $t_q = E(C_{q,2} \oplus E(C_{q,1})) = E(E(C_{q,1}) \oplus E(C_{q,1})) = E(0)$.
    *   So, by querying $0 \| 0$, the adversary learns the value $E(0)$ (as the tag).
    *   Now, in the challenge phase, if the adversary receives a tag $t^* = E(0)$, they know it corresponds to a message ending in 0 (specifically the second block being 0).
    *   If they choose $m_0 = 0 \| 0$ and $m_1 = 0 \| 1^n$.
    *   If $b=0$, tag is $E(0)$.
    *   If $b=1$, tag is $E(C_{2,1} \oplus E(C_{1,1}))$. Since $C_{2,1} \neq E(C_{1,1})$ (because $m'_1 \neq 0$), the tag is not $E(0)$.
    *   So the adversary can distinguish with advantage 1.

    *   **Summary of the Attack:**
    *   **Message Space:** $\{0,1\}^{2n}$ (Two blocks).
    *   **Attack on Integrity (INT-CTXT):**
        1. Query $m = 0 \| 0$. Receive $(C_1, C_2, t)$. Note $t = E(0)$.
        2. Pick random $X \neq C_1$.
        3. Forge $C^* = (X, E(X))$. Tag $t^* = t = E(0)$.
        4. This is valid because $E(E(X) \oplus E(X)) = E(0)$.
        5. $C^*$ is new.
    *   **Attack on Confidentiality (IND-CPA):**
        1. Query $m = 0 \| 0$ to learn $T_{zero} = E(0)$.
        2. Challenge $m_0 = 0 \| 0$, $m_1 = 0 \| 1^n$.
        3. Receive $(C, t)$.
        4. If $t = T_{zero}$, guess $b=0$. Else guess $b=1$.
        5. This works because for $m_0$, $t$ is always $E(0)$. For $m_1$, $t \neq E(0)$.

    *   **Refining the Explanation:**
    *   I should clearly define the schemes.
    *   $\Pi_E$: CBC-ENC with block cipher $E$. Key $K$.
    *   $\Pi_M$: CBC-MAC with block cipher $E$. Key $K$. (Note: same key).
    *   Message space $\mathcal{M} = \{0,1\}^{2n}$.
    *   Show the "constant tag" phenomenon.
    *   Show the leakage.

    *   **Is there any catch?**
    *   "You do *not* need to establish the security of the symmetric encryption and MAC scheme components".
    *   "They should meet appropriate security notions".
    *   CBC-MAC is secure for fixed-length messages. Here we fix length to $2n$.
    *   CBC-ENC is IND-CPA secure.
    *   The failure comes purely from the composition and key reuse.

    *   **Wait, does CBC-MAC work on fixed length?**
    *   Yes, standard CBC-MAC requires fixed length or a specific construction (like ECMH) for variable length.
    *   The prompt implies "a symmetric encryption scheme" (CBC) and "a MAC scheme" (CBC-MAC).
    *   Usually, when discussing generic composition, we assume the underlying schemes work on the inputs provided.
    *   I will assume the message space is fixed length to make CBC-MAC secure on its own, highlighting that the *composition* fails.

    *   **Structure of the Answer:**
    1.  **Definitions:** Define $\Pi_E$ (CBC-ENC) and $\Pi_M$ (CBC-MAC). State they use the same key $K$ and block cipher $E$. Define the composed $\Pi_{\text{EtM}}$.
    2.  **Message Space:** $\mathcal{M} = \{0,1\}^{2n}$ (concatenation of two blocks).
    3.  **Confidentiality Attack (IND-CPA):**
        *   Explain that for messages $m = m_1 \| 0$, the tag is constant $E_K(0)$.
        *   Adversary queries $0 \| 0$ to learn $E_K(0)$.
        *   Adversary distinguishes $0 \| 0$ from $0 \| 1$ by checking if tag is $E_K(0)$.
    4.  **Integrity Attack (INT-CTXT):**
        *   Adversary queries $0 \| 0$ to get $(C_1, C_2, t)$. Note $t = E_K(0)$ and $C_2 = E_K(C_1)$.
        *   Adversary generates random block $X$.
        *   Forges $C^* = (X, E_K(X))$ and $t^* = E_K(0)$.
        *   Verify validity: $MAC(X, E_K(X)) = E_K(E_K(X) \oplus E_K(X)) = E_K(0) = t^*$.
        *   $C^*$ is new.
    5.  **Advantages:** Both attacks have advantage 1 (or negligible probability of failure).

    *   **One detail:** The CBC-MAC usually takes the last block as the tag.
    *   Input $C = C_1 \| C_2$.
    *   $T_0 = 0$.
    *   $T_1 = E(C_1 \oplus T_0) = E(C_1)$.
    *   $T_2 = E(C_2 \oplus T_1) = E(C_2 \oplus E(C_1))$.
    *   Tag is $T_2$.
    *   This matches my derivation.

    *   **Double check the IND-CPA attack.**
    *   Is it possible that $E(C_2 \oplus E(C_1)) = E(0)$ for $m_1 = 0 \| 1$?
    *   $C_1 = E(IV)$.
    *   $C_2 = E(1 \oplus E(IV))$.
    *   Tag $= E(E(1 \oplus E(IV)) \oplus E(E(IV)))$.
    *   For this to be $E(0)$, we need $E(1 \oplus E(IV)) \oplus E(E(IV)) = 0$.
    *   $\implies E(1 \oplus E(IV)) = E(E(IV))$.
    *   $\implies 1 \oplus E(IV) = E(IV)$.
    *   $\implies 1 = 0$. Contradiction.
    *   So yes, the tags are distinct.

    *   **Double check the INT-CTXT attack.**
    *   We need $C^*$ to be *unqueried*.
    *   We queried $m_q = 0 \| 0$.
    *   $C_q = (E(IV_q), E(E(IV_q)))$.
    *   We choose random $X$.
    *   $C^* = (X, E(X))$.
    *   Is it possible $C^* = C_q$?
    *   Only if $X = E(IV_q)$ and $E(X) = E(E(IV_q))$.
    *   Since $IV_q$ is random, $E(IV_q)$ is random.
    *   Probability $X = E(IV_q)$ is $1/2^n$.
    *   So advantage is $1 - 1/2^n \approx 1$.
    *   This is sufficient for "negligible difference".

    *   **Final sanity check.**
    *   Does CBC-MAC work on ciphertexts? Yes, it's a generic MAC.
    *   Does CBC-ENC work on messages? Yes.
    *   Is the key reuse the critical factor?
    *   If keys were different ($K_E, K_M$), then $C_2 = E_{K_E}(m_2 \oplus C_1)$ and $t = E_{K_M}(C_2 \oplus E_{K_M}(C_1))$.
    *   If $m_2=0$, $C_2 = E_{K_E}(C_1)$.
    *   $t = E_{K_M}(E_{K_E}(C_1) \oplus E_{K_M}(C_1))$.
    *   This is not constant. It depends on $C_1$.
    *   So key reuse is essential for the "constant tag" vulnerability.

    *   **Writing the response.**
    *   I will follow the structure derived.
    *   I will define the schemes clearly.
    *   I will state the message space.
    *   I will present the IND-CPA attack.
    *   I will present the INT-CTXT attack.
    *   I will calculate advantages.

    *   **One minor point:** The prompt asks for "details of attacks and adversarial advantages".
    *   I will write out the algorithms for the adversaries.

    *   **Notation:**
    *   $E(\cdot)$ for block cipher.
    *   $K$ for key.
    *   $IV$ for initialization vector.
    *   $m = m_1 \| m_2$.
    *   $C = C_1 \| C_2$.
    *   $t$ for tag.

    *   **Refining the INT-CTXT description.**
    *   The adversary wins if they output $(C^*, t^*)$ such that $Vfy(K, C^*, t^*) = 1$ and $C^* \notin \mathcal{C}_{seen}$.
    *   $\mathcal{C}_{seen}$ contains $(C_{1,q}, C_{2,q})$.
    *   My forgery $(X, E(X))$ is distinct with high probability.

    *   **Refining the IND-CPA description.**
    *   Adversary queries $0,0$. Learns $t_{zero}$.
    *   Challenges $0,0$ vs $0,1$.
    *   Checks if $t = t_{zero}$.

    *   The prompt mentions "restricted message space". I will use $\{0,1\}^{2n}$.

    *   Let's check if there are any other interpretations.
    *   "EtM construction can fail... if the same key is used".
    *   This is a classic example. The "XOR property" or "Malleability" of the block cipher combined with the structure of CBC.
    *   Specifically, $E(x) \oplus E(y)$ is not $E(x \oplus y)$, but if $x=y$, it is 0.
    *   The attack relies on $C_2 = E(C_1)$ which happens when $m_2=0$.
    *   Then $t = E(C_2 \oplus E(C_1)) = E(E(C_1) \oplus E(C_1)) = E(0)$.
    *   This logic is solid.

    *   Final check on "appropriate security notions".
    *   CBC-ENC is IND-CPA secure.
    *   CBC-MAC is INT-CTXT secure for fixed length.
    *   The composition fails.

    *   Ready to write.
