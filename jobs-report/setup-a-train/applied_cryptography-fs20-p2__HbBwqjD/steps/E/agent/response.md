

# Question E: Failure of EtM with Shared Key

## 1. Definition of Generic Security in this Context
**Generic security** for a composition of a symmetric encryption scheme $\Pi_E$ and a MAC scheme $\Pi_M$ means that the resulting Authenticated Encryption (AE) scheme is secure (IND-CPA and INT-CTXT) for **all** possible secure instantiations of $\Pi_E$ and $\Pi_M$, provided that the two schemes are instantiated with **independent** keys. The security holds regardless of the internal structure of $\Pi_E$ and $\Pi_M$, as long as they satisfy their respective definitions.

## 2. Example of Failure with Same Key
We show that if the same key $k$ is used for both the symmetric encryption scheme $\Pi_E$ and the MAC scheme $\Pi_M$, the EtM construction can fail to provide security.

**Schemes and Message Space:**
*   **Message Space:** $\mathcal{M} = \{0, 1\}^n \times \{0, 1\}^n$ (2-block messages).
*   **Encryption ($\Pi_E$):** CBC-mode encryption with block cipher $E_k$.
    For a message $m = (m_1, m_2)$ and random IV $IV$:
    $$c_1 = E_k(m_1 \oplus IV)$$
    $$c_2 = E_k(m_2 \oplus c_1)$$
    Ciphertext $c = (IV, c_1, c_2)$.
*   **MAC ($\Pi_M$):** CBC-MAC with the same block cipher $E_k$.
    For a message (ciphertext) $c = (IV, c_1, c_2)$:
    $$t_1 = E_k(IV)$$
    $$t_2 = E_k(t_1 \oplus c_1)$$
    $$t_3 = E_k(t_2 \oplus c_2)$$
    Tag $t = t_3$.
    *Note: We can simplify the tag computation. Let's use a slightly different standard CBC-MAC definition for the ciphertext:*
    $$Tag_k(IV, c_1, c_2) = E_k(E_k(IV) \oplus c_1 \oplus c_2)$$
    (This is a valid MAC computation for fixed-length inputs).

**Attack on Integrity (INT-CTXT):**
We demonstrate an attack that exploits a **differential property** of the block cipher $E_k$. Assume there exists a non-negligible probability $p$ that a differential $(\Delta, \Delta)$ exists, i.e., for a random $x$:
$$E_k(x \oplus \Delta) \oplus E_k(x) = \Delta$$

1.  **Query:** The adversary queries the encryption oracle on a random message $m = (0, 0)$.
    *   The challenger returns $c = (IV, c_1, c_2)$ and tag $t$.
    *   We have $c_1 = E_k(IV)$ and $c_2 = E_k(c_1) = E_k(E_k(IV))$.
    *   The tag is $t = E_k(E_k(IV) \oplus c_1 \oplus c_2)$.

2.  **Forgery Construction:** The adversary constructs a new candidate ciphertext $c' = (IV', c'_1, c'_2)$ and attempts to use the old tag $t$.
    *   Set $IV' = IV \oplus \Delta$.
    *   Set $c'_1 = c_1 \oplus \Delta$.
    *   Set $c'_2 = c_2 \oplus \Delta$.

3.  **Verification:** The verifier computes the tag $t'$ for $c'$:
    $$t' = E_k(E_k(IV') \oplus c'_1 \oplus c'_2)$$
    Substituting the values:
    $$t' = E_k(E_k(IV \oplus \Delta) \oplus (c_1 \oplus \Delta) \oplus (c_2 \oplus \Delta))$$
    $$t' = E_k(E_k(IV \oplus \Delta) \oplus c_1 \oplus c_2 \oplus \Delta)$$

    Using the differential property $E_k(IV \oplus \Delta) \oplus \Delta = E_k(IV)$:
    $$t' = E_k(E_k(IV) \oplus c_1 \oplus c_2)$$

    Notice that this is exactly the expression for the original tag $t$.
    $$t' = t$$

4.  **Result:** The pair $(c', t)$ is a valid ciphertext-tag pair for the EtM scheme.
    *   Since $\Delta \neq 0$, $c' \neq c$.
    *   The adversary has produced a valid ciphertext $c'$ that was not returned by the encryption oracle (assuming $IV$ is random and the probability of collision is low, or simply by noting $c'$ is a distinct modification).
    *   Thus, the adversary has broken INT-CTXT security.

**Adversarial Advantage:**
The advantage of this adversary is at least the probability $p$ that the differential $(\Delta, \Delta)$ holds for the input $IV$. Since $p$ is non-negligible for block ciphers with known differential vulnerabilities (or can be estimated), the EtM scheme is **not** generically secure when the same key is used.

**Failure of Confidentiality (IND-CPA):**
Similarly, the correlation between the encryption and MAC inputs means the tag may leak information. For example, if the block cipher has a fixed point or linear structure exploited by the key reuse, the tag distribution for $Enc_k(m_0)$ might be distinguishable from $Enc_k(m_1)$, breaking IND-CPA. The independence assumption required for the PRF security of the MAC (with respect to the encryption key) is violated.