

# Question D: Sketch Proof of Generic Security for EtM

## 1. Security Assumptions

To prove that the Encrypt-then-MAC (EtM) composition is generically secure, we assume the following security properties for the component schemes:

1.  **Encryption Scheme ($\Pi_E$):** The symmetric encryption scheme $\Pi_E = (KGen_E, Enc, Dec)$ is **IND-CPA secure** (Indistinguishable under Chosen Plaintext Attacks). This means no probabilistic polynomial-time (PPT) adversary can distinguish the encryption of two chosen messages with non-negligible advantage.
2.  **MAC Scheme ($\Pi_M$):** The message authentication code scheme $\Pi_M = (KGen_M, Tag, Vfy)$ is **EUF-CMA secure** (Existentially Unforgeable under Chosen Message Attacks). This means no PPT adversary can produce a valid tag for a message that was not previously queried to the MAC oracle. We assume the MAC is deterministic for the sake of the integrity reduction (or strongly unforgeable).

## 2. Proof of IND-CPA Security

We prove that if $\Pi_E$ is IND-CPA secure, then the EtM scheme is IND-CPA secure.

**Reduction:**
Let $\mathcal{A}$ be a PPT adversary that breaks the IND-CPA security of the EtM scheme with non-negligible advantage. We construct a PPT adversary $\mathcal{B}$ that breaks the IND-CPA security of $\Pi_E$.

1.  **Setup:** $\mathcal{B}$ receives the public parameters for $\Pi_E$. It samples a MAC key $k_M \xleftarrow{\$} KGen_M$. $\mathcal{B}$ starts $\mathcal{A}$.
2.  **Encryption Queries:** $\mathcal{A}$ adaptively queries messages $m_i$. $\mathcal{B}$ forwards each $m_i$ to its own IND-CPA challenger for $\Pi_E$. The challenger returns $c_i \leftarrow Enc_E(k_E, m_i)$. $\mathcal{B}$ computes $t_i \leftarrow Tag_M(k_M, c_i)$ and returns $(c_i, t_i)$ to $\mathcal{A}$.
3.  **Challenge:** $\mathcal{A}$ outputs two challenge messages $m_0, m_1$. $\mathcal{B}$ forwards them to its challenger, receives $c^* \leftarrow Enc_E(k_E, m_b)$, computes $t^* \leftarrow Tag_M(k_M, c^*)$, and sends $(c^*, t^*)$ to $\mathcal{A}$.
4.  **Output:** $\mathcal{A}$ outputs a bit $b'$. $\mathcal{B}$ outputs $b'$.

**Analysis:**
The view of $\mathcal{A}$ in this simulation is identical to a real IND-CPA game for EtM because:
*   The encryption keys $k_E$ and $k_M$ are generated validly.
*   $\mathcal{B}$ perfectly simulates the EtM encryption oracle using the IND-CPA oracle from $\Pi_E$ and its own knowledge of $k_M$.
*   The challenge ciphertext $(c^*, t^*)$ is distributed exactly as in the real game.

Thus, $\text{Adv}_{\text{EtM}}^{\text{ind-cpa}}(\mathcal{A}) = \text{Adv}_{\Pi_E}^{\text{ind-cpa}}(\mathcal{B})$. Since $\Pi_E$ is IND-CPA secure, the advantage is negligible.

## 3. Proof of INT-CTXT Security

We prove that if $\Pi_M$ is EUF-CMA secure, then the EtM scheme is INT-CTXT secure.

**Reduction:**
Let $\mathcal{A}$ be a PPT adversary that breaks the INT-CTXT security of the EtM scheme with non-negligible advantage. We construct a PPT adversary $\mathcal{B}$ that breaks the EUF-CMA security of $\Pi_M$.

1.  **Setup:** $\mathcal{B}$ receives access to the MAC oracle for $\Pi_M$. It samples an encryption key $k_E \xleftarrow{\$} KGen_E$. $\mathcal{B}$ starts $\mathcal{A}$.
2.  **Encryption Queries:** $\mathcal{A}$ queries messages $m_i$. $\mathcal{B}$ computes $c_i \leftarrow Enc_E(k_E, m_i)$. $\mathcal{B}$ queries $c_i$ to its MAC oracle to obtain $t_i$. $\mathcal{B}$ returns $(c_i, t_i)$ to $\mathcal{A}$ and records the query $c_i$.
3.  **Forgery:** $\mathcal{A}$ outputs a candidate ciphertext $(c^*, t^*)$. $\mathcal{B}$ outputs $(c^*, t^*)$ as its forgery.

**Analysis:**
If $\mathcal{A}$ wins the INT-CTXT game, then:
*   $Dec_{AE}(k, (c^*, t^*)) \neq \perp$. By the definition of EtM decryption, this implies the MAC verification passes: $Vfy_M(k_M, c^*, t^*) = 1$.
*   $(c^*, t^*)$ was not output by the EtM encryption oracle. Since the MAC is deterministic (or we consider the specific tag instance), this implies that $c^*$ was not previously queried to the MAC oracle by $\mathcal{B}$ (otherwise, $\mathcal{B}$ would have returned the same pair $(c^*, t^*)$).

Thus, $\mathcal{B}$ has produced a valid tag $t^*$ for a message $c^*$ that was not queried to the MAC oracle. This constitutes a successful EUF-CMA forgery for $\Pi_M$.
Therefore, $\text{Adv}_{\text{EtM}}^{\text{int-ctxt}}(\mathcal{A}) \leq \text{Adv}_{\Pi_M}^{\text{euf-cma}}(\mathcal{B})$. Since $\Pi_M$ is EUF-CMA secure, the advantage is negligible.

## 4. Conclusion

Since EtM is IND-CPA secure (assuming $\Pi_E$ is IND-CPA) and INT-CTXT secure (assuming $\Pi_M$ is EUF-CMA), and these reductions hold for any instantiation of the components satisfying the assumptions, the EtM construction is generically secure as an Authenticated Encryption scheme.