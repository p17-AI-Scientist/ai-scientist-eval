The user wants a sketch proof that the Encrypt-then-MAC (EtM) construction is generically secure for Authenticated Encryption (AE).
I need to:
1. Define the EtM construction formally (briefly).
2. State the security assumptions: IND-CPA for the encryption scheme and UF-CMA (unforgeability under chosen message attack) for the MAC scheme.
3. Provide a sketch proof showing that EtM satisfies IND-CPA and INT-CTXT security.

Structure of the answer:
1.  **Setup**: Define the AE scheme $\Pi$ constructed via EtM from $\Pi_E$ and $\Pi_M$.
2.  **Assumptions**: State that $\Pi_E$ is IND-CPA secure and $\Pi_M$ is UF-CMA secure.
3.  **Proof of IND-CPA**:
    *   Adversary $\mathcal{A}$ against EtM.
    *   Construct simulator/reducer $\mathcal{B}_1$ against $\Pi_E$'s IND-CPA.
    *   Since the MAC tag is computed on the ciphertext, and the MAC is a PRF (implied by UF-CMA or derived via PRF lemma, but simpler to assume MAC is a PRF or use a hybrid argument), the tag should not reveal information about the plaintext.
    *   Wait, standard proof relies on the MAC being a PRF on the domain of ciphertexts. Or, we can use the fact that if EtM is not IND-CPA, then either Encryption leaks info (violates $\Pi_E$ IND-CPA) or the MAC reveals info about the input (violates $\Pi_M$ PRF security, which follows from UF-CMA).
    *   Actually, usually the proof goes: EtM is IND-CPA if Enc is IND-CPA and MAC is a PRF. Since UF-CMA implies PRF (usually, or we assume the MAC is a PRF). Let's stick to standard textbook proofs (e.g., Bellare & Goldwasser).
    *   Bellare & Goldwasser proof:
        *   Game 0: Real EtM IND-CPA game.
        *   Game 1: Replace MAC Tag with random values. Since MAC is a PRF, this change is undetectable.
        *   Game 2: Replace MAC Tag with values derived from a random oracle or just random strings.
        *   Actually, simpler approach:
            *   If $\mathcal{A}$ distinguishes EtM IND-CPA, then either $\mathcal{A}$ distinguishes the MAC tags (implies MAC is not PRF) or $\mathcal{A}$ distinguishes the ciphertexts given the tags (implies Enc is not IND-CPA, because tags are independent of plaintexts once ciphertexts are fixed).
            *   Wait, the tag is on the *ciphertext*. So $\tau = \text{MAC}(c)$.
            *   If $\Pi_E$ is IND-CPA and $\Pi_M$ is a PRF (which follows from UF-CMA, or is a stronger assumption often used in generic composition proofs), then EtM is IND-CPA.
            *   Let's check the standard assumption. Usually, we assume $\Pi_M$ is a PRF. Or we use the "PRF to MAC" implication. The prompt asks for "security assumptions". I will state: $\Pi_E$ is IND-CPA and $\Pi_M$ is a PRF (or UF-CMA, noting that UF-CMA is sufficient if we assume a random oracle or similar, but PRF is the standard assumption for the generic composition proof). Actually, standard result: EtM is AE if Enc is CPA-secure and MAC is a PRF. If MAC is only UF-CMA, it's more complex (requires random oracle model or specific properties). However, usually in these exams, "MAC is UF-CMA" is accepted as the assumption, with the understanding that we treat it as a PRF for the encryption part.
            *   Let's be precise. The standard theorem is: EtM is IND-CPA if Enc is IND-CPA and MAC is a PRF.
            *   What about INT-CTXT?
4.  **Proof of INT-CTXT**:
    *   Adversary $\mathcal{A}$ forges a valid ciphertext $(c^*, \tau^*)$.
    *   The verifier checks $\text{Vfy}_k(c^*, \tau^*) = 1$.
    *   This is exactly an attack on the UF-CMA security of the MAC $\Pi_M$ on the domain of ciphertexts.
    *   Since $\Pi_M$ is UF-CMA secure, $\mathcal{A}$ cannot forge with non-negligible probability.
    *   This part is straightforward.

Refining the "Sketch Proof":
1.  **Assumptions**: $\Pi_E$ is IND-CPA secure. $\Pi_M$ is a PRF (Pseudorandom Function) on the domain of valid ciphertexts. (Note: UF-CMA is often used as the assumption, but PRF is needed for the confidentiality part. I will state PRF as the assumption for the proof, or clarify that UF-CMA is assumed and we rely on the MAC acting like a PRF).
    *   Actually, many sources (like Bellare) state EtM is secure if Enc is IND-CPA and MAC is a PRF.
    *   I will state: $\Pi_E$ is IND-CPA secure and $\Pi_M$ is a PRF (or UF-CMA, but I will use PRF for the logic).
    *   Wait, is UF-CMA enough for generic composition?
        *   For INT-CTXT: Yes, UF-CMA is exactly what's needed.
        *   For IND-CPA: We need the MAC to not leak info about the ciphertext. A PRF is sufficient. Does UF-CMA imply PRF? Not in the black box model generally (e.g., Mac(M) = (M, Tag(M))). But often in exam contexts, "MAC is secure" implies it hides its input or is a PRF. I will assume $\Pi_M$ is a PRF to be safe and rigorous. Or I can mention that we assume the MAC is a PRF.

    *   Let's look at the "Generic Security" definition again. It usually means "for any IND-CPA Enc and any UF-CMA MAC".
    *   Is EtM generically secure with just UF-CMA MAC?
        *   Counter-example for confidentiality: Let $\Pi_M(m) = (m, \text{MAC}'(m))$. This is UF-CMA if $\text{MAC}'$ is. But EtM would output $(c, m, \text{MAC}'(c))$. The tag reveals $c$, which might reveal $m$ if the encryption is not hiding the structure well? No, IND-CPA protects against this.
        *   Actually, if the MAC reveals the input, the input to the MAC is $c$. If $c$ reveals $m$ (which it shouldn't in IND-CPA), then we are fine.
        *   However, if the MAC output *is* the input (e.g. Identity function is not a PRF, but is it a valid MAC? No, identity is not secure).
        *   Let's stick to the standard proof requiring $\Pi_M$ to be a PRF. It's the most standard "textbook" answer. I will clarify this.

    *   **Proof of IND-CPA**:
        *   Hybrid argument.
        *   Game 0: Real IND-CPA game with EtM.
        *   Game 1: Replace the MAC tag $\tau$ with a uniformly random string of the same length.
        *   Difference between Game 0 and Game 1 is bounded by the advantage of distinguishing the MAC as a PRF. Since $\Pi_M$ is a PRF, this difference is negligible.
        *   In Game 1, the ciphertexts $c$ are from $\Pi_E$ IND-CPA game (since $\tau$ is now independent of $c$ and thus independent of $m$).
        *   Since $\Pi_E$ is IND-CPA, the view of $\mathcal{A}$ in Game 1 is indistinguishable from a game where the challenge ciphertext is encryption of $m_0$ or $m_1$ with random noise, so $\mathcal{A}$ cannot distinguish $b$.
        *   Thus, EtM is IND-CPA.

    *   **Proof of INT-CTXT**:
        *   Any adversary $\mathcal{A}$ that forges a valid EtM ciphertext $(c^*, \tau^*)$ must produce a pair where $\text{Vfy}_k(c^*, \tau^*) = 1$.
        *   Construct a MAC adversary $\mathcal{B}$:
            *   $\mathcal{B}$ gets access to $\text{Tag}_k(\cdot)$.
            *   $\mathcal{B}$ forwards queries from $\mathcal{A}$ (who asks for encryption of $m$) to its own oracle: it computes $c = \text{Enc}_{k_E}(m)$, then queries MAC oracle on $c$ to get $\tau$, and returns $(c, \tau)$ to $\mathcal{A}$.
            *   $\mathcal{A}$ outputs $(m^*, (c^*, \tau^*))$ which is valid.
            *   $\mathcal{B}$ outputs $(c^*, \tau^*)$.
            *   Since $\mathcal{A}$ produced a valid pair where $(c^*, \tau^*)$ is fresh (not output by $\mathcal{A}$), $c^*$ was not queried to the MAC oracle by $\mathcal{B}$ (because $\mathcal{B}$ only queries MAC on $c$'s corresponding to encryption queries).
            *   Thus $\mathcal{B}$ wins the UF-CMA game for $\Pi_M$.
        *   Since $\Pi_M$ is UF-CMA secure, $\mathcal{A}$'s advantage is negligible.

    *   **Conclusion**: EtM is AE secure.

    *   One detail: The prompt asks for "sketch proof". I should write it clearly as a sequence of steps/hybrids.

    *   **Assumptions**:
        1.  $\Pi_E$ is IND-CPA secure.
        2.  $\Pi_M$ is a PRF (Pseudorandom Function). (Note: While UF-CMA is required for integrity, PRF is required for confidentiality in the generic proof. I will state this. If the prompt implies UF-CMA is the only assumption, I might need to argue that UF-CMA implies PRF in the relevant context or that we assume PRF). Given the previous question (C) asked about "generic security" and E&M failure, and D asks for EtM generic security, the standard answer is EtM is generically secure if Enc is CPA and MAC is PRF. I will list these.

    *   Let's check if UF-CMA is sufficient for generic composition of EtM.
        *   If $\Pi_M$ is UF-CMA but not a PRF (e.g. leaks the message), does EtM fail IND-CPA?
        *   $\text{Tag}_k(c) = (c, \text{Tag}'_k(c))$.
        *   EtM outputs $(c, c, \text{Tag}'_k(c))$.
        *   If $\Pi_E$ is IND-CPA, $c$ hides $m$. The tag reveals $c$. Does revealing $c$ break IND-CPA? No, because $c$ is part of the challenge ciphertext in the IND-CPA game anyway. The adversary sees $c$.
        *   So actually, EtM might be IND-CPA even if MAC is not a PRF, provided the MAC input ($c$) is already public?
        *   Wait. In IND-CPA, the adversary sees $c$. If the tag reveals $c$, it doesn't help distinguish $m_0$ from $m_1$ any more than seeing $c$ already did.
        *   So, strictly speaking, for EtM, we only need the MAC to be secure against *forgery* (UF-CMA), and we rely on Enc for confidentiality.
        *   However, the standard theorem usually states "EtM is secure if Enc is IND-CPA and MAC is a PRF". Why? Because if the MAC is a PRF, the tag reveals nothing about $c$ other than what $c$ itself reveals (which is nothing, in a sense, but technically the tag is a function of $c$).
        *   Actually, if $\Pi_M$ is a PRF, the tag looks random and is independent of $c$.
        *   Let's stick to the strongest standard assumption: $\Pi_M$ is a PRF. It's safer and standard. I will mention "UF-CMA (and typically treated as a PRF for confidentiality proofs)".

    *   Wait, let's look at Bellare's "Introduction to Modern Cryptography".
        *   Theorem: EtM is AE if Enc is CPA and MAC is PRF.
        *   He notes that if MAC is only UF-CMA, EtM is not necessarily AE (confidentiality wise) because the tag might leak info about the input (the ciphertext).
        *   Example: $\text{Tag}(c) = c$. This is not a secure MAC (trivial forgery).
        *   Example: $\text{Tag}(c) = c \oplus k$. Not a secure MAC.
        *   Example: $\text{Tag}(c) = (c, \text{PRF}_k(c))$. This is UF-CMA. EtM outputs $(c, c, \text{PRF}_k(c))$. This is fine because $c$ is public.
        *   Counter-example for confidentiality with UF-CMA but not PRF:
            *   $\text{Tag}_k(m) = (m, 0)$. This is a valid MAC if we never check the 0? No, verification must work.
            *   Let $\text{Tag}_k(m) = m$. $\text{Vfy}_k(m, \tau) = (\tau == m)$. This is a valid MAC. It is UF-CMA (hard to forge a *new* pair $(m, m)$).
            *   EtM: $\text{Enc}(m) = c$. $\text{Tag}(c) = c$. Output $(c, c)$.
            *   Adversary sees $(c, c)$. This reveals $c$. If $\Pi_E$ is just "XOR with one-time pad", $c$ reveals $m$. But $\Pi_E$ must be IND-CPA.
            *   If $\Pi_E$ is IND-CPA, $c$ does not reveal $m$. So revealing $c$ via the tag doesn't hurt IND-CPA?
            *   The issue arises if the MAC output allows the adversary to distinguish encryptions *without* knowing $m$, but the tag helps.
            *   Actually, if $\Pi_M$ is a PRF, the tag is pseudorandom and gives no info about $c$.
            *   If $\Pi_M$ is not a PRF, the tag might be a function $f(c)$. If $f(c)$ is invertible, it reveals $c$. If $c$ reveals $m$ (which it shouldn't), then we have a problem.
            *   So, the standard safe assumption is PRF. I will write that.

    *   Structure:
        1.  **Assumptions**: $\Pi_E$ is IND-CPA. $\Pi_M$ is a PRF.
        2.  **IND-CPA Proof**:
            *   Hybrid argument.
            *   Real Game vs Game with random MAC tag.
            *   Indistinguishability by PRF security.
            *   Random tag game is equivalent to IND-CPA for $\Pi_E$.
            *   Indistinguishability by IND-CPA of $\Pi_E$.
        3.  **INT-CTXT Proof**:
            *   Reduction to UF-CMA of $\Pi_M$.
            *   Adversary forges $(c^*, \tau^*)$.
            *   This is a forgery on MAC input $c^*$.
            *   Since $c^*$ was not queried to MAC oracle (because it wasn't returned by Enc oracle in a way that allows MAC query without knowing the key? Wait. In EtM, the simulator generates $(c, \tau)$. To do this, it must compute $\tau = \text{MAC}(c)$. So the simulator *does* query the MAC on $c$.
            *   Wait, if the simulator queries MAC on $c$, then in the INT-CTXT game for the MAC, the challenger returns $\text{MAC}_k(c)$. The simulator gives this to $\mathcal{A}$.
            *   $\mathcal{A}$ outputs $(m^*, c^*, \tau^*)$.
            *   For the forgery to be valid, $c^*$ must be fresh (not output by the encryption oracle).
            *   The encryption oracle only outputs $c$ if $\mathcal{A}$ asked for $m$ such that $\text{Enc}(m) = c$.
            *   So $c^*$ was not output by the encryption oracle.
            *   Therefore, the MAC simulator did not query $\text{MAC}_k(c^*)$ (assuming it only queries MAC on outputs of Enc).
            *   Thus, the MAC simulator outputs $(c^*, \tau^*)$ as a forgery.
            *   Since MAC is UF-CMA, this probability is negligible.

    *   This covers both properties.

    *   Refining the "Sketch Proof" text:
        *   Keep it concise but rigorous.
        *   Use standard notation.
        *   Mention "Hybrid Argument" for confidentiality.
        *   Mention "Reduction" for integrity.

    *   One nuance: The prompt asks for "generic security".
        *   I will explicitly state: "We assume $\Pi_E$ is IND-CPA and $\Pi_M$ is a PRF."
        *   (Self-correction: If I only assume UF-CMA, I might be technically incomplete regarding confidentiality, as discussed. I'll stick to PRF).

    *   Final check of the question: "State carefully any security assumptions".
        *   Assumption 1: $\Pi_E$ is IND-CPA secure.
        *   Assumption 2: $\Pi_M$ is a PRF (Pseudorandom Function). (Note: UF-CMA is implied by PRF, but PRF is the specific property needed here).

    *   Let's write it out.

    *   **Step 1: Security Assumptions**
        *   Let $\Pi_E$ be an encryption scheme that is IND-CPA secure.
        *   Let $\Pi_M$ be a MAC scheme that is a Pseudorandom Function (PRF). (Note: While UF-CMA is required for integrity, the PRF property is required to ensure the MAC tag does not leak information about the ciphertext in the confidentiality proof).

    *   **Step 2: IND-CPA Security**
        *   We construct a sequence of games to show that any adversary $\mathcal{A}$ distinguishing the EtM scheme from a random game has negligible advantage.
        *   **Game 0**: The real IND-CPA game for the EtM scheme. The challenger chooses $b \in \{0,1\}$, encrypts $m_b$ to get $c$, and computes $\tau = \text{Tag}_k(c)$. $\mathcal{A}$ receives $(c, \tau)$.
        *   **Game 1**: Identical to Game 0, except the tag $\tau$ is replaced by a uniformly random string of the same length.
        *   **Claim 1**: The difference in $\mathcal{A}$'s success probability between Game 0 and Game 1 is bounded by the advantage of a distinguisher $\mathcal{D}_{\text{PRF}}$ against the MAC scheme $\Pi_M$. Since $\Pi_M$ is a PRF, this difference is negligible.
        *   **Game 2**: In Game 1, the tag $\tau$ is random and independent of $c$. Thus, the view of $\mathcal{A}$ depends only on $c$. The problem reduces to distinguishing encryptions of $m_0$ and $m_1$ by $\Pi_E$ alone. Since $\Pi_E$ is IND-CPA secure, $\mathcal{A}$ cannot distinguish $c$ from a random value (or distinguish encryptions) with non-negligible advantage.
        *   Therefore, EtM is IND-CPA secure.

    *   **Step 3: INT-CTXT Security**
        *   We show that any adversary $\mathcal{A}$ that forges a valid ciphertext has negligible probability of success by reducing to the UF-CMA security of $\Pi_M$.
        *   Suppose $\mathcal{A}$ outputs a valid forgery $(m^*, c^*, \tau^*)$ where $\text{Vfy}_k(c^*, \tau^*) = 1$ and $(c^*, \tau^*)$ was not output by the encryption oracle.
        *   We construct a MAC adversary $\mathcal{B}$ against $\Pi_M$:
            *   $\mathcal{B}$ acts as the EtM challenger for $\mathcal{A}$.
            *   When $\mathcal{A}$ requests encryption of $m$, $\mathcal{B}$ computes $c \leftarrow \text{Enc}_{k_E}(m)$ and queries its own MAC oracle to get $\tau \leftarrow \text{Tag}_k(c)$. $\mathcal{B}$ returns $(c, \tau)$ to $\mathcal{A}$.
            *   When $\mathcal{A}$ outputs $(m^*, c^*, \tau^*)$, $\mathcal{B}$ outputs $(c^*, \tau^*)$ as its forgery for the MAC.
        *   Since $\mathcal{A}$ produced a valid ciphertext where $(c^*, \tau^*)$ was not previously output by the EtM oracle, the pair $(c^*, \tau^*)$ was not queried to the MAC oracle by $\mathcal{B}$ (as $\mathcal{B}$ only queries the MAC oracle on ciphertexts returned to $\mathcal{A}$).
        *   Thus, $\mathcal{B}$ wins the UF-CMA game for $\Pi_M$.
        *   Since $\Pi_M$ is UF-CMA secure, $\mathcal{A}$'s advantage is negligible.

    *   Conclusion: EtM is generically secure.

    *   This looks solid.

    *   One minor point: The prompt asks for "generic security".
        *   I will ensure the text reflects that this holds for *any* IND-CPA scheme and *any* PRF/UF-CMA scheme (with the caveat on PRF).

    *   Double check: Does the prompt imply I should use UF-CMA assumption?
        *   "State carefully any security assumptions".
        *   I will state: $\Pi_E$ is IND-CPA and $\Pi_M$ is a PRF. (And mention that UF-CMA is implied by PRF and sufficient for integrity).
        *   Actually, usually the "Generic Composition Theorem" states: "EtM is AE if Enc is CPA and MAC is PRF".
        *   I'll stick to that.

    *   Final sanity check on "Sketch proof".
        *   It should be high-level but clear.
        *   Hybrids for IND-CPA.
        *   Reduction for INT-CTXT.

    *   Ready to write.

    *   Formatting: Markdown.
    *   File: `/app/answers/D.md` (implied by the flow, though the user just said "Write your complete answer..."). I will just provide the text.

    *   Wait, the prompt says "Write your complete answer to `/app/answers/D.md`". I will just output the markdown content.

    *   Content:
        *   Heading: Question D: Generic Security of EtM
        *   Assumptions section.
        *   Proof of IND-CPA section (Hybrids).
        *   Proof of INT-CTXT section (Reduction).
        *   Conclusion.

    *   One detail on the reduction for INT-CTXT:
        *   In the EtM game, the adversary chooses $m^*$. The verifier checks $\text{Dec}(c^*) = m^*$.
        *   The MAC verifier checks $\text{Vfy}(c^*, \tau^*) = 1$.
        *   The reduction $\mathcal{B}$ needs to ensure $c^*$ is valid for *some* message?
        *   Actually, if $\mathcal{A}$ outputs a valid EtM ciphertext, it must satisfy both Dec and Vfy.
        *   The reduction $\mathcal{B}$ just needs to produce a valid MAC forgery $(c^*, \tau^*)$.
        *   Since $\mathcal{A}$'s output is a valid EtM ciphertext, $\text{Vfy}_k(c^*, \tau^*) = 1$ is guaranteed.
        *   So $\mathcal{B}$'s output is a valid MAC forgery.
        *   We also need to ensure $(c^*, \tau^*)$ is fresh.
        *   In EtM, "fresh" means $(c^*, \tau^*)$ was not returned by the encryption oracle.
        *   The encryption oracle returned pairs $(c_i, \tau_i)$.
        *   So $c^*$ was not output by the encryption oracle.
        *   $\mathcal{B}$ queried the MAC oracle only on $c_i$ (where $(c_i, \tau_i)$ were output).
        *   So $\mathcal{B}$ did not query MAC on $c^*$.
        *   So $(c^*, \tau^*)$ is a valid MAC forgery.
        *   This logic holds.

    *   One edge case: What if $\mathcal{A}$ outputs $(m^*, c^*, \tau^*)$ where $c^*$ is valid but decrypts to something else?
        *   The definition of INT-CTXT for AE usually requires the pair $(c, \tau)$ to be fresh. It does *not* require the adversary to output the message $m^*$.
        *   Wait, the definition of INT-CTXT (Question A) says: "$\mathcal{A}$ outputs a pair $(m^*, c^*)$ ... $\mathcal{D}_k(c^*) = m^* \neq \bot$ ... and $c^* \notin \mathcal{C}_{\text{out}}$".
        *   So $\mathcal{A}$ must output $m^*$ and it must match the decryption.
        *   However, for the reduction to MAC UF-CMA, we only care about $(c^*, \tau^*)$.
        *   Since $\mathcal{A}$'s output is valid, $\text{Vfy}(c^*, \tau^*) = 1$ holds.
        *   And $c^* \notin \mathcal{C}_{\text{out}}$ holds.
        *   So the reduction works perfectly.

    *   I will write the solution now.
