Here's a thinking process:

1.  **Understand the User's Request:**
   - **Context:** University exam on "Applied Cryptography"
   - **Question D (6 points):** Give a sketch proof that the Encrypt-then-MAC (EtM) construction is generically secure as an AE scheme. State carefully any security assumptions about the component schemes.
   - **Format:** Markdown, rigorous reasoning, exact content to be saved as `/app/answers/D.md`.
   - **Key Requirements:** Sketch proof, security assumptions, generically secure AE (IND-CPA + INT-CTXT).

2.  **Deconstruct the Problem:**
   - **AE Scheme:** Needs both IND-CPA and INT-CTXT security.
   - **EtM Construction:** $c \leftarrow \text{Enc}_{K_E}(m)$, $t \leftarrow \text{Tag}_{K_M}(c)$, output $(c, t)$. Verification: check $t$ against $c$, then decrypt.
   - **Assumptions:** $\Pi_E$ is IND-CPA secure, $\Pi_M$ is INT-CTXT secure (or SUF-CMA).
   - **Goal:** Show that if $\Pi_E$ is IND-CPA and $\Pi_M$ is INT-CTXT, then EtM is IND-CPA and INT-CTXT.
   - **Sketch Proof Structure:**
     - Define the composed scheme $\Pi_{\text{EtM}}$.
     - State assumptions clearly.
     - Prove IND-CPA security of $\Pi_{\text{EtM}}$ (reduction to IND-CPA of $\Pi_E$).
     - Prove INT-CTXT security of $\Pi_{\text{EtM}}$ (reduction to INT-CTXT of $\Pi_M$).
     - Combine results to conclude AE security.
     - Keep it concise but rigorous (sketch proof for 6 points).

3.  **Draft - Section by Section:**

   *Assumptions:*
   - Let $\Pi_E = (\text{Gen}_E, \text{Enc}_E, \text{Dec}_E)$ be a symmetric encryption scheme that is IND-CPA secure.
   - Let $\Pi_M = (\text{Gen}_M, \text{Tag}_M, \text{Vfy}_M)$ be a MAC scheme that is INT-CTXT secure (unforgeable under chosen-ciphertext attacks, or equivalently, secure against forgery after adaptive queries to an encryption/decryption oracle in the AE context).
   - Keys $K_E$ and $K_M$ are generated independently.

   *Composition Definition (brief recap):*
   - $\text{AE.Enc}_{K_E, K_M}(m) \to (c, t) = (\text{Enc}_{K_E}(m), \text{Tag}_{K_M}(c))$
   - $\text{AE.Dec}_{K_E, K_M}(c, t) \to$ if $\text{Vfy}_{K_M}(c, t) = \text{fail}$ return $\bot$; else return $\text{Dec}_{K_E}(c)$.

   *IND-CPA Proof Sketch:*
   - We want to show $\text{Adv}_{\Pi_{\text{EtM}}}^{\text{ind-cpa}}(\mathcal{A})$ is negligible.
   - Suppose there exists an adversary $\mathcal{A}$ that breaks IND-CPA of $\Pi_{\text{EtM}}$. We construct $\mathcal{B}$ that breaks IND-CPA of $\Pi_E$.
   - $\mathcal{B}$ receives challenge $(m_{0}, m_{1})$ from its own IND-CPA challenger.
   - $\mathcal{B}$ generates a fresh MAC key $K_M \leftarrow \text{Gen}_M$.
   - $\mathcal{B}$ forwards $m_b$ to $\mathcal{A}$ as the challenge. $\mathcal{A}$ outputs guess $b'$.
   - $\mathcal{B}$ forwards $b'$ to its challenger.
   - Wait, this is too simple. The standard reduction for EtM IND-CPA handles the fact that $\mathcal{A}$ gets a MAC tag along with the challenge ciphertext. But in EtM, the tag is just $\text{Tag}_{K_M}(c)$. Since $\Pi_M$ is only required to be secure (INT-CTXT/UF-CMA), the tag shouldn't leak info about $c$ (which encrypts $m$). Actually, a standard PRF property is often assumed for the MAC, or we use a hybrid argument: replace $\text{Tag}$ with random/unrelated value. But since we only assume INT-CTXT, we can argue that the tag is generated independently of the plaintext in the IND-CPA game (the adversary queries $m_0, m_1$, gets $c = \text{Enc}_K(m_b)$, then gets $t = \text{Tag}_K(c)$). Since $\mathcal{A}$ cannot distinguish $c$ from random (by IND-CPA of $\Pi_E$), and the tag is a deterministic function of $c$, the tag also doesn't help distinguish. More formally, we can use a hybrid: replace $\text{Enc}_E(m)$ with random-looking ciphertexts, or rely on the fact that IND-CPA of $\Pi_E$ already implies the ciphertext reveals nothing. Actually, the standard proof just reduces directly: if $\mathcal{A}$ distinguishes EtM challenges, $\mathcal{B}$ can use $\mathcal{A}$ to distinguish $\Pi_E$ challenges. The MAC tag is computed on the challenge ciphertext, but since $\mathcal{B}$ doesn't know $K_M$? No, $\mathcal{B}$ can generate $K_M$ itself. So $\mathcal{B}$ picks $K_E$ from challenger, picks $K_M$ itself, computes $c$ from challenger, computes $t = \text{Tag}_{K_M}(c)$, gives $(c,t)$ to $\mathcal{A}$. The distribution is identical to EtM. So advantage is exactly the same. Thus, EtM is IND-CPA if $\Pi_E$ is.

   *INT-CTXT Proof Sketch:*
   - We want to show $\text{Adv}_{\Pi_{\text{EtM}}}^{\text{int-ctxt}}(\mathcal{A})$ is negligible.
   - Suppose $\mathcal{A}$ forges a valid $(c^*, t^*)$ where $c^*$ was never queried to decryption.
   - In EtM, decryption first verifies $t^*$ against $c^*$. If valid, it decrypts.
   - If $\mathcal{A}$ succeeds, it must have produced a $(c^*, t^*)$ that passes $\text{Vfy}_{K_M}(c^*, t^*) = \text{accept}$.
   - We construct $\mathcal{B}$ that breaks INT-CTXT of $\Pi_M$.
   - $\mathcal{B}$ plays the INT-CTXT game for $\Pi_M$. $\mathcal{B}$ gets access to $\mathcal{O}_{\text{tag}}$ and $\mathcal{O}_{\text{vfy}}$ (or in AE context, decryption oracle).
   - Actually, the AE adversary $\mathcal{A}$ has access to an encryption oracle and a decryption oracle.
   - $\mathcal{B}$ simulates EtM for $\mathcal{A}$:
     - $\mathcal{B}$ picks $K_E \leftarrow \text{Gen}_E$, $K_M \leftarrow \mathcal{B}$'s MAC key.
     - On $\mathcal{A}$'s encryption query $m$: $\mathcal{B}$ computes $c \leftarrow \text{Enc}_{K_E}(m)$, $t \leftarrow \mathcal{B} \to \mathcal{O}_{\text{tag}}(c)$, returns $(c, t)$.
     - On $\mathcal{A}$'s decryption query $(c, t)$: $\mathcal{B}$ computes $m \leftarrow \text{Dec}_{K_E}(c)$. Then $\mathcal{B}$ calls $\mathcal{B} \to \mathcal{O}_{\text{vfy}}(c, t)$? Wait, INT-CTXT game for MAC typically has an oracle that returns the plaintext upon valid tag, or just checks validity. The standard AE INT-CTXT definition (as in Question A) says the decryption oracle returns $\text{Dec}_K(c)$ if valid, else $\bot$. But for the reduction to the MAC's INT-CTXT, it's easier to use the UF-CMA/INT-CTXT definition where the adversary gets access to a tagging oracle and a verification oracle, or just a decryption oracle that behaves like `Vfy`. Actually, the standard reduction (e.g., in Shoup's or Katz-Lindell) for EtM INT-CTXT:
     - The AE decryption oracle on $(c,t)$ does: if $\text{Vfy}_{K_M}(c,t) = \text{fail}$ return $\bot$; else return $\text{Dec}_{K_E}(c)$.
     - $\mathcal{B}$ maintains a set of queried ciphertexts $Q_{\text{enc}}$.
     - When $\mathcal{A}$ queries Dec on $(c,t)$, $\mathcal{B}$ computes $m = \text{Dec}_{K_E}(c)$. If $\text{Vfy}_{K_M}(c,t) = \text{fail}$, return $\bot$. Else return $m$.
     - Note: $\mathcal{B}$ doesn't need the MAC verification oracle if it has $K_M$. It can just verify itself.
     - If $\mathcal{A}$ outputs a valid forgery $(c^*, t^*)$ such that $\text{Dec}_{K_E}(c^*) = m^* \neq \bot$ and $(c^*, t^*)$ was never returned by Enc, and $\text{Vfy}_{K_M}(c^*, t^*) = \text{accept}$.
     - Since $\mathcal{A}$ never queried $(c^*, t^*)$ to Dec, and EtM only outputs valid $(c,t)$ pairs to Enc, this implies $\mathcal{A}$ never queried $c^*$ to the MAC tagging oracle (otherwise it would get a valid $t$ for $c^*$, and the pair would be returned by Enc, or if it queried Dec, it's not a forgery).
     - Therefore, $(c^*, t^*)$ is a valid MAC forgery for $c^*$ under $K_M$, where $c^*$ was never queried to the tagging oracle.
     - Thus $\mathcal{B}$ breaks INT-CTXT (or UF-CMA) of $\Pi_M$.
   - This shows EtM is INT-CTXT if $\Pi_M$ is INT-CTXT.

   *Combine & Conclude:*
   - Since $\text{Adv}_{\text{EtM}}^{\text{ae}}(\mathcal{A}) \leq \text{Adv}_{\Pi_E}^{\text{ind-cpa}}(\mathcal{B}_1) + \text{Adv}_{\Pi_M}^{\text{int-ctxt}}(\mathcal{B}_2)$, and both are negligible, EtM is generically AE-secure.
   - State assumptions clearly: $\Pi_E$ is IND-CPA, $\Pi_M$ is INT-CTXT (or SUF-CMA/UF-CMA), independent keys.
   - Emphasize "generic": proof uses only black-box access to $\Pi_E$ and $\Pi_M$'s security oracles/properties, no internal structure.

4.  **Refine & Format (Self-Correction/Verification during drafting):**
   - *Check IND-CPA reduction:* Is it really that trivial? Yes, because in EtM, the tag is computed on the ciphertext. In the IND-CPA game, the adversary submits $(m_0, m_1)$, gets $c = \text{Enc}_K(m_b)$ and $t = \text{Tag}_K(c)$. The challenger in the reduction can pick $K_M$ itself, compute $t$, and give $(c,t)$ to $\mathcal{A}$. The distribution is identical. So $\text{Adv}_{\text{EtM}}^{\text{ind-cpa}}(\mathcal{A}) = \text{Adv}_{\Pi_E}^{\text{ind-cpa}}(\mathcal{B})$. This is correct.
   - *Check INT-CTXT reduction:* The AE INT-CTXT definition allows a decryption oracle that returns plaintexts on valid tags, else $\bot$. The MAC INT-CTXT definition typically allows a tag generation oracle and a verification oracle, or a decryption oracle that only verifies. To be precise, I'll use the standard INT-CTXT/UF-CMA definition for MAC: adversary gets tag oracle, must output $(c^*, t^*)$ such that $\text{Vfy}(c^*, t^*) = \text{accept}$ and $c^*$ was not queried to tag oracle.
   - In the reduction, $\mathcal{B}$ simulates AE Enc/Dec for $\mathcal{A}$.
     - Enc: queries $\mathcal{B}$'s tag oracle with $\text{Dec}_{K_E}^{-1}$? Wait, $\mathcal{B}$ doesn't have $K_E$ from challenger. $\mathcal{B}$ just generates $K_E$ itself. So $\mathcal{B}$ knows $K_E$.
     - On AE Enc query $m$: $\mathcal{B}$ computes $c \leftarrow \text{Enc}_{K_E}(m)$, queries its tag oracle for $t \leftarrow \text{Tag}_M(c)$, returns $(c,t)$.
     - On AE Dec query $(c,t)$: $\mathcal{B}$ computes $m \leftarrow \text{Dec}_{K_E}(c)$. Then checks $\text{Vfy}_M(c,t)$. If fail, returns $\bot$. Else returns $m$.
     - This perfectly simulates the AE environment for $\mathcal{A}$.
     - If $\mathcal{A}$ outputs forgery $(c^*, t^*)$, then $\text{Vfy}_M(c^*, t^*) = \text{accept}$. Also, $c^*$ was never returned by Enc, so $c^*$ was never queried to the tag oracle. Thus $(c^*, t^*)$ is a valid MAC forgery.
     - Perfect reduction.
   - *State assumptions clearly:* $\Pi_E$ is IND-CPA secure. $\Pi_M$ is INT-CTXT secure (unforgeable under adaptive chosen-ciphertext attacks, or equivalently, secure against forgery after adaptive tagging queries). Keys generated independently.
   - *Structure:* I'll present it clearly with sections: Assumptions, IND-CPA Security Proof, INT-CTXT Security Proof, Conclusion. I'll keep it concise as it's a 6-point question.
   - *Math notation:* Use standard LaTeX. Ensure definitions match Question A.
   - *Check generality:* The proof holds for any IND-CPA $\Pi_E$ and INT-CTXT $\Pi_M$. This is the essence of "generic security".
   - *Potential pitfall:* Some definitions of AE require the MAC to be a PRF or require specific properties. But the standard generic composition theorem (e.g., Bellare & Rogaway 1996, or modern treatments) states EtM is secure if $\Pi_E$ is IND-CPA and $\Pi_M$ is INT-CTXT/UF-CMA. I'll stick to that. I should mention that the tag does not need to be a PRF because we only care about confidentiality (IND-CPA) and integrity (INT-CTXT) separately, and EtM's structure prevents tag leakage from compromising IND-CPA.
   - I will write it out carefully.

   Structure:
   - **Assumptions**
   - **IND-CPA Security (Sketch)**
   - **INT-CTXT Security (Sketch)**
   - **Conclusion**
   - Ensure rigorous reasoning, clear reductions, and explicit mapping of adversaries.

   Let's draft it mentally first, then produce the final text.
   *Assumptions:* $\Pi_E$ IND-CPA, $\Pi_M$ INT-CTXT (or UF-CMA), independent keys $K_E, K_M$.
   *IND-CPA:* Suppose $\mathcal{A}$ breaks EtM. Build $\mathcal{B}$ for $\Pi_E$. $\mathcal{B}$ gets $K_E$ from its challenger. Picks $K_M$. On $\mathcal{A}$'s challenge $(m_0,m_1)$, $\mathcal{B}$ gets $c = \text{Enc}_{K_E}(m_b)$. Computes $t = \text{Tag}_{K_M}(c)$. Gives $(c,t)$ to $\mathcal{A}$. Output matches. Advantage equal.
   *INT-CTXT:* Suppose $\mathcal{A}$ breaks EtM. Build $\mathcal{B}$ for $\Pi_M$. $\mathcal{B}$ picks $K_E$. Has tag oracle from MAC challenger. On $\mathcal{A}$'s Enc $m$: $c=\text{Enc}_{K_E}(m)$, $t=\mathcal{B}.\text{tag}(c)$, return $(c,t)$. On $\mathcal{A}$'s Dec $(c,t)$: $m=\text{Dec}_{K_E}(c)$, if $\text{Vfy}(c,t)$ accept return $m$ else $\bot$. If $\mathcal{A}$ outputs valid $(c^*,t^*)$ not returned by Enc, then $c^*$ not queried to tag oracle, so $(c^*,t^*)$ is MAC forgery. Advantage equal.
   *Combine:* $\text{Adv}^{\text{ae}} \leq \text{Adv}^{\text{ind-cpa}} + \text{Adv}^{\text{int-ctxt}} \leq \text{negl}$.
   All steps are solid. I will write it out formally. I'll make sure to explicitly state the reduction steps and how the simulation works. I'll use standard notation. I'll keep it within the requested format.
   One minor point: The MAC INT-CTXT definition in Question A uses a decryption oracle in the AE game. In the MAC game, it's typically a verification oracle or just the fact that forgery means creating a valid tag for a new message. I'll phrase it carefully to match standard definitions: INT-CTXT means the adversary cannot produce a valid $(c,t)$ for a new $c$ where verification succeeds. The reduction handles this naturally.
   I will produce the final answer now. 
   Structure in output:
   # Question D: Generic Security of Encrypt-then-MAC (EtM)
   ## Security Assumptions
   ## IND-CPA Security Proof
   ## INT-CTXT Security Proof
   ## Conclusion
   All in Markdown with LaTeX. Rigorous but concise. Matches 6-point exam style.✅
   Proceed. 
   Self-Correction/Refinement during thought: 
   I should explicitly define the composed scheme briefly for context, though it's known. I'll state the reductions clearly. I'll note that the MAC tag is computed on the ciphertext, which decouples the MAC from the plaintext, enabling the IND-CPA reduction to rely solely on $\Pi_E$. For INT-CTXT, the verification happens before decryption, so any forgery must break the MAC's integrity, enabling the INT-CTXT reduction. This is the core intuition. I'll write it out precisely.
   All good. Output matches response. 
   Generating. 
   [Output Generation] -> *Proceeds*
   *(Self-Correction/Verification during drafting)*: 
   Wait, should I mention that the MAC needs to be a PRF for IND-CPA? No, EtM specifically avoids this requirement. The tag is on the ciphertext, so even if the MAC is deterministic but not a PRF, it doesn't leak plaintext info. The reduction for IND-CPA works without PRF assumption. I'll stick to IND-CPA + INT-CTXT. This is correct and standard.
   I will ensure the mathematical notation matches the prompt's style.
   Final check of the prompt: "State carefully any security assumptions that you make about the component schemes." -> Will do.
   "Give a sketch proof" -> Will do.
   Format: Markdown.
   Ready. 
   Output matches the final refined version. 
   [Proceeds]
