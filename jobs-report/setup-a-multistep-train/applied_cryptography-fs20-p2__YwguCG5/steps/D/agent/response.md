

### Security Assumptions

To prove the generic security of the Encrypt-then-MAC (EtM) composition, we make the following assumptions about the component schemes:
1.  **Encryption Scheme ($\Pi_E$):** The symmetric encryption scheme is **IND-CPA secure**. This means no efficient adversary can distinguish between the encryption of two chosen plaintexts with non-negligible advantage.
2.  **MAC Scheme ($\Pi_M$):** The MAC scheme is **INT-CTXT secure** (unforgeable under chosen message attacks) and is a **secure Pseudorandom Function (PRF)**. 
    *   *Note on the PRF assumption:* While INT-CTXT guarantees that an adversary cannot forge tags, IND-CPA security of the composition requires that the tags do not leak any information about the underlying message or ciphertext. This property is satisfied if the MAC tags are indistinguishable from random strings (i.e., the MAC is a PRF).

---

### Proof Sketch for INT-CTXT Security

We aim to show that if an adversary $\mathcal{A}$ can forge a valid ciphertext for $\Pi_{\text{EtM}}$, we can construct an adversary $\mathcal{B}$ that forges a valid tag for $\Pi_M$.

**Reduction:**
Let $\mathcal{A}$ be an adversary that breaks the INT-CTXT security of $\Pi_{\text{EtM}}$ with non-negligible advantage $\epsilon$. $\mathcal{A}$ produces a valid forgery $(c^*, t^*)$ such that $\text{Vfy}_M(k_M, (c^*, t^*)) = 1$ and $(c^*, t^*)$ was not previously output by the EtM encryption oracle.

We construct $\mathcal{B}$ as follows:
1.  **Setup:** $\mathcal{B}$ generates a key $k_E \leftarrow \text{KGen}_E(1^\lambda)$ and acts as the challenger for $\mathcal{A}$. $\mathcal{B}$ also has access to a MAC oracle $\mathcal{O}_{\text{tag}}(\cdot)$ for the MAC scheme $\Pi_M$.
2.  **Simulation:** $\mathcal{B}$ provides $\mathcal{A}$ with the encryption oracle for $\Pi_{\text{EtM}}$. When $\mathcal{A}$ queries the oracle with a message $m$, $\mathcal{B}$ computes $c \leftarrow \text{Enc}_E(k_E, m)$ and obtains a tag $t \leftarrow \mathcal{O}_{\text{tag}}(c)$. $\mathcal{B}$ returns $(c, t)$ to $\mathcal{A}$.
3.  **Forgery:** When $\mathcal{A}$ outputs a candidate ciphertext $(c^*, t^*)$, $\mathcal{B}$ outputs $(c^*, t^*)$ as its own forgery for $\Pi_M$.

**Analysis:**
*   **Validity:** If $\mathcal{A}$ wins, $\text{Vfy}_M(k_M, (c^*, t^*)) = 1$. Since $\mathcal{B}$ uses the same MAC key $k_M$ (implicitly via the oracle), $\mathcal{B}$'s forgery is valid.
*   **Unqueried Ciphertext:** In the EtM scheme, the encryption oracle only outputs $c$ values that correspond to queries made to the MAC oracle by $\mathcal{B}$. Since $\mathcal{A}$'s forgery $(c^*, t^*)$ was never output by the EtM oracle, $\mathcal{B}$ never queried $c^*$ to the MAC oracle.
*   **Conclusion:** $\mathcal{B}$ wins the INT-CTXT game for $\Pi_M$ with the same probability as $\mathcal{A}$ wins for $\Pi_{\text{EtM}}$. Thus, $\Pi_{\text{EtM}}$ is INT-CTXT secure.

---

### Proof Sketch for IND-CPA Security

We use a **hybrid argument** involving a sequence of games to show that if $\mathcal{A}$ can distinguish encryptions in $\Pi_{\text{EtM}}$, it implies either the encryption scheme or the MAC scheme is insecure.

Let $\mathcal{A}$ be an adversary against the IND-CPA security of $\Pi_{\text{EtM}}$. We define the following games:

*   **Game 0 (Real Game):** The standard IND-CPA experiment for $\Pi_{\text{EtM}}$. $\mathcal{A}$ submits $m_0, m_1$. The challenger picks $b \in \{0, 1\}$, computes $c \leftarrow \text{Enc}_E(k_E, m_b)$, computes $t \leftarrow \text{Tag}_M(k_M, c)$, and returns $(c, t)$ to $\mathcal{A}$.
*   **Game 1 (Random Tags):** Identical to Game 0, except the MAC tags are replaced by truly random strings. When $\mathcal{A}$ queries an encryption of $m$, the oracle returns $(c, t)$ where $c \leftarrow \text{Enc}_E(k_E, m)$ and $t \leftarrow \text{Random}()$.
    *   *Transition:* The difference in $\mathcal{A}$'s advantage between Game 0 and Game 1 is bounded by the advantage of a PRF adversary $\mathcal{D}$ against $\Pi_M$. $\mathcal{D}$ distinguishes the output of $\text{Tag}_M(k_M, \cdot)$ from a random function. Since $\Pi_M$ is a secure PRF, this difference is negligible.
*   **Game 2 (Random Ciphertexts / No Message Dependence):** In Game 1, the tags $t$ are uniformly random and independent of the ciphertext $c$. Therefore, $t$ contains no information about $m_b$. The adversary's view is effectively restricted to $c \leftarrow \text{Enc}_E(k_E, m_b)$.
    *   *Transition:* We can construct an adversary $\mathcal{A}'$ against the IND-CPA security of $\Pi_E$. $\mathcal{A}'$ runs $\mathcal{A}$, answers encryption queries using its own encryption oracle (ignoring any tag generation, or generating random tags to match Game 1), and forwards $\mathcal{A}$'s guess for $b$. The advantage difference is bounded by $\text{Adv}_{\Pi_E}^{\text{ind-cpa}}(\mathcal{A}')$.

**Conclusion:**
By the triangle inequality, the advantage of $\mathcal{A}$ in Game 0 is:
$$ \text{Adv}_{\Pi_{\text{EtM}}}^{\text{ind-cpa}}(\mathcal{A}) \leq \text{Adv}_{\Pi_M}^{\text{prf}}(\mathcal{D}) + \text{Adv}_{\Pi_E}^{\text{ind-cpa}}(\mathcal{A}') $$
Since both the PRF advantage of the MAC and the IND-CPA advantage of the Encryption scheme are negligible by assumption, the advantage of $\mathcal{A}$ against $\Pi_{\text{EtM}}$ is also negligible. Thus, $\Pi_{\text{EtM}}$ is IND-CPA secure.