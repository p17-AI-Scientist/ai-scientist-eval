

# Security Assumptions

To prove the generic security of the Encrypt-then-MAC (EtM) construction, we make the following standard assumptions about the component schemes:
1. **Symmetric Encryption $\mathcal{E}$ is IND-CPA secure:** No probabilistic polynomial-time (PPT) adversary can distinguish encryptions of two chosen messages with non-negligible advantage.
2. **MAC $\mathcal{M}$ is UF-CMA (Unforgeable under Chosen Message Attack) secure:** No PPT adversary can produce a valid tag for a fresh message with non-negligible advantage. (EUF-CMA is also sufficient; UF-CMA matches the INT-CTXT notion exactly.)

We assume keys for the two components are generated independently: $k_E \leftarrow \text{KGen}_E(1^\lambda)$ and $k_M \leftarrow \text{KGen}_M(1^\lambda)$.

---

# EtM Construction

Given $\mathcal{E} = (\text{KGen}_E, \text{Enc}, \text{Dec})$ and $\mathcal{M} = (\text{KGen}_M, \text{Tag}, \text{Vfy})$, the AE scheme $\Pi = \text{EtM}(\mathcal{E}, \mathcal{M})$ operates as follows:
- **KeyGen:** Output $(k_E, k_M)$.
- **Enc($(k_E, k_M), m$):** 
  1. $c \leftarrow \text{Enc}_{k_E}(m)$
  2. $t \leftarrow \text{Tag}_{k_M}(c)$
  3. Output $c \| t$ (or a tuple $(c, t)$).
- **Dec($(k_E, k_M), c \| t$):**
  1. If $\text{Vfy}_{k_M}(c, t) = \text{reject}$, output $\bot$.
  2. Otherwise, output $\text{Dec}_{k_E}(c)$.

*Note: MAC verification is performed before decryption. This ordering is crucial for INT-CTXT security.*

---

# Proof Sketch for IND-CPA Security

**Claim:** If $\mathcal{E}$ is IND-CPA secure, then EtM is IND-CPA secure.

**Reduction:** Suppose there exists a PPT adversary $\mathcal{A}$ that breaks IND-CPA security of EtM with non-negligible advantage. We construct a PPT adversary $\mathcal{B}$ that breaks IND-CPA security of $\mathcal{E}$.

$\mathcal{B}$ receives an IND-CPA challenge oracle $\mathcal{O}_{\text{Enc}}$ and a hidden bit $b$ from the $\mathcal{E}$-challenger. $\mathcal{B}$ performs the following:
1. Generates a MAC key $k_M \leftarrow \text{KGen}_M(1^\lambda)$ independently of the encryption game.
2. Runs $\mathcal{A}$, simulating the EtM encryption oracle:
   - On encryption query $m$ from $\mathcal{A}$, $\mathcal{B}$ queries $\mathcal{O}_{\text{Enc}}(m)$ to obtain $c$, computes $t \leftarrow \text{Tag}_{k_M}(c)$, and returns $(c, t)$ to $\mathcal{A}$.
3. When $\mathcal{A}$ issues its challenge pair $(m_0, m_1)$, $\mathcal{B}$ forwards them to its own challenger, receives $c^* \leftarrow \mathcal{O}_{\text{Enc}}(m_b)$, computes $t^* \leftarrow \text{Tag}_{k_M}(c^*)$, and sends $(c^*, t^*)$ to $\mathcal{A}$.
4. $\mathcal{A}$ outputs a guess $b'$. $\mathcal{B}$ outputs $b'$ as its guess for the $\mathcal{E}$ game.

**Analysis:** 
- The distribution of $(c, t)$ returned to $\mathcal{A}$ is identical to a real EtM encryption because $c$ is a valid encryption of $m$ under a real key, and $t$ is a valid MAC tag on $c$ under an independently generated key.
- Since $k_M$ is generated locally and independently of $b$, the MAC tags reveal no information about which message was encrypted. Thus, $\mathcal{A}$'s view in the simulation is statistically identical to its view in the real EtM IND-CPA game.
- Therefore, $\text{Adv}_{\Pi}^{\text{IND-CPA}}(\mathcal{A}) = \text{Adv}_{\mathcal{E}}^{\text{IND-CPA}}(\mathcal{B})$. If EtM were insecure, $\mathcal{E}$ would be insecure, contradicting the assumption.

---

# Proof Sketch for INT-CTXT Security

**Claim:** If $\mathcal{M}$ is UF-CMA secure, then EtM is INT-CTXT secure.

**Reduction:** Suppose there exists a PPT adversary $\mathcal{A}$ that breaks INT-CTXT security of EtM with non-negligible advantage. We construct a PPT adversary $\mathcal{B}$ that breaks UF-CMA security of $\mathcal{M}$.

$\mathcal{B}$ receives a UF-CMA tag oracle $\mathcal{O}_{\text{Tag}}$ from the $\mathcal{M}$-challenger. $\mathcal{B}$ performs the following:
1. Generates an encryption key $k_E \leftarrow \text{KGen}_E(1^\lambda)$ independently.
2. Runs $\mathcal{A}$, simulating the EtM encryption oracle:
   - On encryption query $m$ from $\mathcal{A}$, $\mathcal{B}$ computes $c \leftarrow \text{Enc}_{k_E}(m)$, queries $\mathcal{O}_{\text{Tag}}(c)$ to obtain $t$, and returns $(c, t)$ to $\mathcal{A}$.
3. When $\mathcal{A}$ outputs a candidate forgery $(m^*, c^*, t^*)$, $\mathcal{B}$ checks validity:
   - If $\text{Vfy}_{k_M}(c^*, t^*) = \text{accept}$ and $(c^*, t^*)$ was never returned by the simulation oracle, $\mathcal{B}$ outputs $(c^*, t^*)$ as a MAC forgery.
   - Otherwise, $\mathcal{B}$ outputs $\bot$.

**Analysis:**
- EtM decryption verifies the MAC *before* decryption. Thus, any ciphertext $(c^*, t^*)$ that passes EtM decryption (i.e., outputs $\neq \bot$) must satisfy $\text{Vfy}_{k_M}(c^*, t^*) = \text{accept}$.
- INT-CTXT requires that $(c^*, t^*)$ be fresh (not output by the encryption oracle). Since $\mathcal{B}$ only ever queried $\mathcal{O}_{\text{Tag}}$ on ciphertexts it generated itself, a fresh accepted pair $(c^*, t^*)$ corresponds exactly to a valid MAC forgery on a fresh message.
- The encryption key $k_E$ is generated locally and does not affect MAC verification or the tagging oracle. Therefore, $\mathcal{A}$'s view is identically distributed to the real EtM INT-CTXT game.
- Consequently, $\text{Adv}_{\Pi}^{\text{INT-CTXT}}(\mathcal{A}) \leq \text{Adv}_{\mathcal{M}}^{\text{UF-CMA}}(\mathcal{B})$. If EtM were insecure, $\mathcal{M}$ would be insecure, contradicting the assumption.

---

# Conclusion: Generic Security

An AE scheme is *generically secure* if its security holds for any instantiation of the underlying encryption and MAC schemes, provided they satisfy their respective security notions, and if the reductions treat the other component as a black box (or generate keys independently). 

The above reductions demonstrate precisely this: 
- IND-CPA security of EtM reduces solely to IND-CPA security of $\mathcal{E}$, with the MAC treated as an independent, non-leaking tagging primitive.
- INT-CTXT security of EtM reduces solely to UF-CMA security of $\mathcal{M}$, with the encryption treated as a black-box transformation of messages to ciphertexts.

Since EtM achieves both IND-CPA and INT-CTXT security under these assumptions, it is generically secure as an authenticated encryption scheme. This completes the sketch proof.