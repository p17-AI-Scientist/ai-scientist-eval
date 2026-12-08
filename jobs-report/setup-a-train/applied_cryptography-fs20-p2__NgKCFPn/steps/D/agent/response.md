

# Question D: Generic Security of Encrypt-then-MAC (EtM)

## Security Assumptions
To prove that the Encrypt-then-MAC (EtM) composition is generically secure, we assume the following black-box security properties for the component schemes:
1. **Encryption Scheme $\Pi_E$:** $\Pi_E$ is **IND-CPA secure**. That is, for any PPT adversary $\mathcal{A}_E$, $\text{Adv}_{\Pi_E}^{\text{ind-cpa}}(\mathcal{A}_E)$ is negligible.
2. **MAC Scheme $\Pi_M$:** $\Pi_M$ is **INT-CTXT secure** (unforgeable under adaptive chosen-ciphertext attacks). That is, for any PPT adversary $\mathcal{A}_M$, $\text{Adv}_{\Pi_M}^{\text{int-ctxt}}(\mathcal{A}_M)$ is negligible.
3. **Key Generation:** The encryption key $K_E \leftarrow \text{KGen}_E(1^\lambda)$ and MAC key $K_M \leftarrow \text{KGen}_M(1^\lambda)$ are generated independently.

The EtM composition $\Pi_{\text{EtM}}$ operates as follows:
- $\text{AE.Enc}_{K_E,K_M}(m) \rightarrow (c,t) = (\text{Enc}_{K_E}(m), \text{Tag}_{K_M}(c))$
- $\text{AE.Dec}_{K_E,K_M}(c,t) \rightarrow$ if $\text{Vfy}_{K_M}(c,t) = \text{fail}$ return $\bot$; else return $\text{Dec}_{K_E}(c)$.

## IND-CPA Security Proof (Sketch)
We prove that if $\Pi_E$ is IND-CPA secure, then $\Pi_{\text{EtM}}$ is IND-CPA secure.

**Reduction:** Suppose there exists a PPT adversary $\mathcal{A}$ that breaks IND-CPA of $\Pi_{\text{EtM}}$ with non-negligible advantage. We construct a PPT adversary $\mathcal{B}$ that breaks IND-CPA of $\Pi_E$.

1. $\mathcal{B}$ receives a public parameter from its IND-CPA challenger and chooses $K_E$ from the challenger. $\mathcal{B}$ independently samples $K_M \leftarrow \text{KGen}_M(1^\lambda)$.
2. $\mathcal{B}$ provides the key material $(K_E, K_M)$ to $\mathcal{A}$ (conceptually simulating the AE environment).
3. When $\mathcal{A}$ submits a challenge pair $(m_0, m_1)$, $\mathcal{B}$ forwards them to its own IND-CPA challenger.
4. The challenger returns $c \leftarrow \text{Enc}_{K_E}(m_b)$ for a random $b \in \{0,1\}$.
5. $\mathcal{B}$ computes the tag $t \leftarrow \text{Tag}_{K_M}(c)$ and returns the composite ciphertext $(c, t)$ to $\mathcal{A}$.
6. $\mathcal{A}$ outputs a guess $b'$. $\mathcal{B}$ forwards $b'$ to its challenger.

**Correctness of Simulation:** The view of $\mathcal{A}$ is perfectly distributed as in the real EtM IND-CPA game. The tag $t$ is computed using $\text{Tag}_{K_M}$ on the challenge ciphertext $c$, exactly as specified by EtM. No additional information is revealed.
**Advantage Relation:** $\text{Adv}_{\Pi_{\text{EtM}}}^{\text{ind-cpa}}(\mathcal{A}) = \text{Adv}_{\Pi_E}^{\text{ind-cpa}}(\mathcal{B})$. Since $\Pi_E$ is IND-CPA secure, $\text{Adv}_{\Pi_{\text{EtM}}}^{\text{ind-cpa}}(\mathcal{A})$ is negligible.

*Note:* The reduction does not require the MAC to be a PRF. Because the tag is computed on the ciphertext, and IND-CPA of $\Pi_E$ guarantees that $c$ reveals no information about $m$, the tag inherently leaks no plaintext information either.

## INT-CTXT Security Proof (Sketch)
We prove that if $\Pi_M$ is INT-CTXT secure, then $\Pi_{\text{EtM}}$ is INT-CTXT secure.

**Reduction:** Suppose there exists a PPT adversary $\mathcal{A}$ that forges a valid ciphertext for $\Pi_{\text{EtM}}$ with non-negligible probability. We construct a PPT adversary $\mathcal{B}$ that breaks INT-CTXT of $\Pi_M$.

1. $\mathcal{B}$ interacts with its INT-CTXT challenger for $\Pi_M$, gaining access to a tagging oracle $\mathcal{O}_{\text{tag}}(\cdot)$ and a verification oracle $\mathcal{O}_{\text{vfy}}(\cdot, \cdot)$ (or equivalently, the ability to verify tags).
2. $\mathcal{B}$ independently samples $K_E \leftarrow \text{KGen}_E(1^\lambda)$ and simulates the EtM environment for $\mathcal{A}$:
   - **Encryption Oracle Simulation:** On $\mathcal{A}$'s query $m$, $\mathcal{B}$ computes $c \leftarrow \text{Enc}_{K_E}(m)$, queries $t \leftarrow \mathcal{O}_{\text{tag}}(c)$, and returns $(c, t)$.
   - **Decryption Oracle Simulation:** On $\mathcal{A}$'s query $(c, t)$, $\mathcal{B}$ computes $m \leftarrow \text{Dec}_{K_E}(c)$. It then calls $\mathcal{O}_{\text{vfy}}(c, t)$. If verification succeeds, $\mathcal{B}$ returns $m$; otherwise, it returns $\bot$.
3. $\mathcal{B}$ forwards whatever $\mathcal{A}$ outputs as its forgery $(c^*, t^*)$ to its INT-CTXT challenger.

**Correctness of Simulation:** $\mathcal{B}$ perfectly simulates the EtM AE encryption and decryption oracles. Crucially, $\mathcal{B}$ has $K_E$ locally, so it can compute $c$ from $m$ and decrypt $c$ without any external oracle. The only external oracle used is the MAC's tag/verification oracle.
**Forgery Translation:** If $\mathcal{A}$ succeeds, it outputs $(c^*, t^*)$ such that $\text{Vfy}_{K_M}(c^*, t^*) = \text{accept}$ and $c^*$ was never returned by the simulated encryption oracle. Since the simulation only returns $(c, t)$ pairs where $t = \mathcal{O}_{\text{tag}}(c)$, the condition that $(c^*, t^*)$ was never returned implies $c^*$ was never queried to $\mathcal{O}_{\text{tag}}$. Thus, $(c^*, t^*)$ constitutes a valid MAC forgery for a fresh ciphertext $c^*$.
**Advantage Relation:** $\text{Adv}_{\Pi_{\text{EtM}}}^{\text{int-ctxt}}(\mathcal{A}) \leq \text{Adv}_{\Pi_M}^{\text{int-ctxt}}(\mathcal{B})$. Since $\Pi_M$ is INT-CTXT secure, $\text{Adv}_{\Pi_{\text{EtM}}}^{\text{int-ctxt}}(\mathcal{A})$ is negligible.

## Conclusion
The EtM composition satisfies both IND-CPA and INT-CTXT security under the sole assumptions that the underlying encryption is IND-CPA secure and the underlying MAC is INT-CTXT secure. The reductions are black-box, meaning they use only the standard security oracles of the component schemes without exploiting internal algorithms or structural properties. Therefore, **EtM is generically secure as an AE scheme.**