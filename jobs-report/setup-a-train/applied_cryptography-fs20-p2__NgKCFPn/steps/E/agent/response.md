

# Question E: Failure of EtM with Key Reuse

## 1. Setup and Message Space
We consider an Authenticated Encryption (AE) scheme constructed via the **Encrypt-then-MAC (EtM)** composition. To demonstrate the failure, we define the following components:
*   **Symmetric Encryption $\Pi_E$:** CBC-mode encryption using a pseudorandom permutation $E_K$ with key $K \in \{0,1\}^n$. We fix the initialization vector to $IV = 0^n$ for all messages (a common restriction in textbook key-reuse examples).
*   **MAC Scheme $\Pi_M$:** CBC-MAC using the *same* key $K$ and $IV = 0^n$. We define a restricted message space of exactly two blocks: $\mathcal{M} = \{0,1\}^n \times \{0,1\}^n$. The tag output by $\Pi_M$ for a ciphertext $c = (c_1, c_2)$ is the full internal state $(t_1, t_2)$, where $t_1 = E_K(IV \oplus c_1)$ and $t_2 = E_K(t_1 \oplus c_2)$. (Note: Outputting the full path is a valid MAC definition for fixed-length messages).
*   **EtM Construction:** 
    *   $\text{AE.Enc}_K(m_1, m_2)$ computes $c_1 = E_K(m_1 \oplus IV)$, $c_2 = E_K(m_2 \oplus c_1)$, and $t_1, t_2$ as above. Outputs $C = (c_1, c_2, t_1, t_2)$.
    *   $\text{AE.Dec}_K(C)$ verifies $t_1, t_2$; if valid, returns $\text{Dec}_K(c_1, c_2)$.

## 2. Failure of Confidentiality (IND-CPA)
We show an adversary $\mathcal{A}$ that breaks IND-CPA security with advantage 1.

*   **Attack:** $\mathcal{A}$ chooses two challenge messages:
    *   $m^{(0)} = (0^n, 0^n)$
    *   $m^{(1)} = (0^n, 1^n)$
*   **Challenge:** The challenger picks $b \xleftarrow{\$} \{0,1\}$ and encrypts $m^{(b)}$, returning $C^* = (c_1^*, c_2^*, t_1^*, t_2^*)$.
*   **Analysis:**
    *   For $m^{(0)}$, we have $c_1^* = E_K(0^n)$ and $c_2^* = E_K(0^n \oplus c_1^*) = E_K(c_1^*)$. The first MAC block is $t_1^* = E_K(0^n \oplus c_1^*) = E_K(c_1^*)$. Thus, **$c_2^* = t_1^*$**.
    *   For $m^{(1)}$, we have $c_1^* = E_K(0^n)$ and $c_2^* = E_K(1^n \oplus c_1^*)$. The first MAC block is still $t_1^* = E_K(c_1^*)$. Since $E_K$ is a permutation and $1^n \neq 0^n$, **$c_2^* \neq t_1^*$** with probability 1.
*   **Adversary's Guess:** $\mathcal{A}$ checks if $c_2^* == t_1^*$. If true, output $b'=0$; else output $b'=1$.
*   **Advantage:** $\text{Adv}_{\text{EtM}}^{\text{ind-cpa}}(\mathcal{A}) = 1$. The tag directly reveals the relationship between the ciphertext blocks, leaking the plaintext's second block.

## 3. Failure of Integrity (INT-CTXT)
We show an adversary $\mathcal{A}$ that forges a valid ciphertext with advantage 1.

*   **Attack:**
    1.  $\mathcal{A}$ queries the encryption oracle for $m = (0^n, 0^n)$.
    2.  The oracle returns $C = (c_1, c_2, t_1, t_2)$. From the IND-CPA analysis above, we know $c_2 = t_1$.
    3.  $\mathcal{A}$ constructs a forgery $C' = (c_1', c_2', t_1', t_2')$ by modifying the ciphertext:
        *   $c_1' = c_1$
        *   $c_2' = c_1$
        *   $t_1' = E_K(0^n \oplus c_1') = E_K(c_1) = t_1$
        *   $t_2' = E_K(t_1' \oplus c_2') = E_K(t_1 \oplus c_1) = E_K(E_K(c_1) \oplus c_1)$. 
        *   Wait, a simpler forgery: Set $c_2' = c_2 \oplus \Delta$? No, we need $t_2'$ to match.
        *   Let's use the standard CBC-MAC extension: If we change $c_2$ to $c_2 \oplus \delta$, the tag changes to $E_K(t_1 \oplus c_2 \oplus \delta)$. This requires computing a new PRP evaluation.
        *   **Better Forgery:** Observe that $c_2 = t_1$. Construct $C^* = (c_1, c_1, t_1, t_2)$.
            *   Verify MAC: $t_1^* = E_K(c_1) = t_1$. $t_2^* = E_K(t_1^* \oplus c_1) = E_K(c_1 \oplus c_1) = E_K(0^n)$.
            *   Wait, does $t_2$ from the original query equal $E_K(0^n)$? Yes, because $t_2 = E_K(t_1 \oplus c_2) = E_K(c_1 \oplus c_1) = E_K(0^n)$.
            *   So if we output $C_{forged} = (c_1, c_1, t_1, E_K(0^n))$, it verifies perfectly. Since $\mathcal{A}$ knows $t_2 = E_K(0^n)$, they can just output $(c_1, c_1, t_1, t_2)$.
    4.  $\mathcal{A}$ outputs $C_{forged} = (c_1, c_1, t_1, t_2)$.
*   **Verification:**
    *   Decryption of $(c_1, c_1)$ yields $m' = (c_1, 0^n) = (E_K(0^n), 0^n)$, which is valid.
    *   MAC verification: $t_1$ matches $E_K(c_1)$. $t_2$ matches $E_K(t_1 \oplus c_1)$. The tag is valid.
*   **New Ciphertext:** $C_{forged} \neq C$ because $c_2 \neq c_1$ (as $E_K$ is a permutation and $c_1 \neq 0^n$ w.h.p).
*   **Advantage:** $\text{Adv}_{\text{EtM}}^{\text{int-ctxt}}(\mathcal{A}) = 1$. The adversary successfully forged a new valid ciphertext by exploiting the fact that the ciphertext block $c_2$ was identical to the MAC intermediate value $t_1$.

## Conclusion
Using the same key $K$ for both CBC encryption and CBC-MAC causes the MAC intermediate values to linearly relate to the encryption intermediate values. This breaks confidentiality (the tag reveals plaintext structure) and integrity (the structure allows trivial ciphertext modification and tag recomputation). Thus, **key reuse in EtM is strictly forbidden for generic security.**