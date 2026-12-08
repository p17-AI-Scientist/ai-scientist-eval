

# Question D: Generic Security of Encrypt-then-MAC (EtM)

## Security Assumptions

To prove the generic security of the **Encrypt-then-MAC (EtM)** construction, we rely on the following assumptions about the component schemes:
1.  **IND-CPA Security of Encryption:** The symmetric encryption scheme $\Pi_E = (\text{KGen}_E, \text{Enc}, \text{Dec})$ is indistinguishable under chosen-plaintext attacks (IND-CPA secure).
2.  **Pseudorandom Function (PRF) Security of MAC:** The message authentication code scheme $\Pi_M = (\text{KGen}_M, \text{Tag}, \text{Vfy})$ is a secure pseudorandom function (PRF). 
    *   *Note:* While **UF-CMA** (Unforgeability under Chosen Message Attack) is the standard definition for MAC integrity, the **PRF** property is required in the generic composition proof to ensure the MAC tag does not leak information about the ciphertext during the confidentiality game. (Note that a secure PRF is also a secure UF-CMA MAC).

## Sketch Proof of Security

We prove that the EtM construction is a secure Authenticated Encryption (AE) scheme by showing it satisfies IND-CPA and INT-CTXT security.

### 1. Proof of IND-CPA Security (Confidentiality)

We use a hybrid argument to show that an adversary $\mathcal{A}$ cannot distinguish the encryption of $m_0$ from $m_1$ in the EtM scheme.

*   **Game 0 (Real Game):** The challenger chooses $b \in \{0, 1\}$, computes the ciphertext $c \leftarrow \text{Enc}_{k_E}(m_b)$, and computes the tag $\tau \leftarrow \text{Tag}_{k_M}(c)$. $\mathcal{A}$ receives $(c, \tau)$.
*   **Game 1 (Random Tag Game):** Identical to Game 0, except the tag $\tau$ is replaced by a uniformly random string $r$ of the same length. The pair $(c, r)$ is given to $\mathcal{A}$.
*   **Transition 0 $\to$ 1:** The only difference is that $\tau$ is a PRF output in Game 0 and a random string in Game 1. By the PRF security of $\Pi_M$, no efficient adversary can distinguish between a PRF evaluation and a random string with non-negligible advantage. Thus, the advantage of $\mathcal{A}$ in distinguishing Game 0 from Game 1 is negligible.
*   **Game 2 (IND-CPA for $\Pi_E$):** In Game 1, the tag $r$ is uniformly random and independent of the message $m_b$. Therefore, the view of $\mathcal{A}$ depends solely on the ciphertext $c$. Since $\Pi_E$ is IND-CPA secure, $\mathcal{A}$ cannot distinguish between $c$ being an encryption of $m_0$ or $m_1$ with non-negligible advantage.

**Conclusion:** Since the transition between games is negligible, EtM is IND-CPA secure.

### 2. Proof of INT-CTXT Security (Integrity)

We show that any adversary $\mathcal{A}$ that forges a valid ciphertext with non-negligible probability can be used to break the UF-CMA security of the MAC scheme $\Pi_M$.

*   **Reduction:** Let $\mathcal{B}$ be a MAC adversary interacting with a UF-CMA challenger for $\Pi_M$. $\mathcal{B}$ uses $\mathcal{A}$ as a subroutine to mount an attack on EtM.
    1.  $\mathcal{B}$ initializes $\mathcal{A}$ with the EtM challenge.
    2.  When $\mathcal{A}$ queries the encryption oracle with a message $m$:
        *   $\mathcal{B}$ computes $c \leftarrow \text{Enc}_{k_E}(m)$.
        *   $\mathcal{B}$ queries its own MAC oracle to obtain $\tau \leftarrow \text{Tag}_k(c)$.
        *   $\mathcal{B}$ returns the pair $(c, \tau)$ to $\mathcal{A}$.
    3.  Eventually, $\mathcal{A}$ outputs a forgery $(m^*, c^*, \tau^*)$.
    4.  $\mathcal{B}$ outputs $(c^*, \tau^*)$ as its forgery for the MAC.

*   **Analysis:**
    *   **Validity:** Since $\mathcal{A}$'s output is a valid EtM ciphertext, it must satisfy $\text{Vfy}_{k_M}(c^*, \tau^*) = 1$. Thus, $\mathcal{B}$'s output is a valid MAC tag for $c^*$.
    *   **Freshness:** For $\mathcal{A}$ to win, the ciphertext pair $(c^*, \tau^*)$ must not have been output by the EtM encryption oracle. Since $\mathcal{B}$ only queries its MAC oracle on ciphertexts $c$ that it returns to $\mathcal{A}$, the value $c^*$ was never queried to the MAC oracle.
    *   Therefore, $(c^*, \tau^*)$ is a valid, fresh forgery for $\Pi_M$.

**Conclusion:** Since $\Pi_M$ is UF-CMA secure, $\mathcal{B}$'s advantage is negligible. Consequently, $\mathcal{A}$'s ability to forge an EtM ciphertext is negligible. EtM is INT-CTXT secure.

### Final Statement
Since the EtM construction satisfies both IND-CPA and INT-CTXT security under the assumptions that $\Pi_E$ is IND-CPA secure and $\Pi_M$ is a secure PRF, **EtM is generically secure as an AE scheme.**