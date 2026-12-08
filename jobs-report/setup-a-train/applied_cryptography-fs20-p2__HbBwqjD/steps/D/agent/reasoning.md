The user wants a sketch proof of the generic security of the Encrypt-then-MAC (EtM) composition for Authenticated Encryption (AE).
The composition is:
$Gen \rightarrow (k_E, k_M)$
$Enc_{AE}(k, m) \rightarrow (c, t) = (Enc_E(k_E, m), Tag_M(k_M, c))$
$Dec_{AE}(k, (c, t)) \rightarrow$
  if $Vfy_M(k_M, c, t) \neq 1$ return $\bot$
  else return $Dec_E(k_E, c)$

Security notions to prove:
1. IND-CPA (Indistinguishability under Chosen Plaintext Attacks)
2. INT-CTXT (Integrity of Ciphertexts)

Security assumptions:
- $\Pi_E$ is IND-CPA secure.
- $\Pi_M$ is EUF-CMA (Existential Unforgeability under Chosen Message Attacks) secure. (Note: Sometimes INT-CTXT is sufficient, but EUF-CMA is the standard definition for MACs used in AE proofs. I should state the assumption clearly).

Structure of the proof:
1. Define the AE security game.
2. Break it down into two games.
   - Game 1: Prove IND-CPA.
     - Adversary $\mathcal{A}$ interacts with the AE scheme.
     - Reduce to IND-CPA of $\Pi_E$.
     - The simulator $\mathcal{B}$ simulates the EtM scheme for $\mathcal{A}$.
     - $\mathcal{B}$ needs to answer encryption queries. It generates $k_E, k_M$.
     - For encryption queries $m_i$, $\mathcal{B}$ computes $c_i \leftarrow Enc_E(k_E, m_i)$ and $t_i \leftarrow Tag_M(k_M, c_i)$.
     - For the challenge, $\mathcal{B}$ gets $m_0, m_1$ from $\mathcal{A}$, forwards them to its own IND-CPA challenger, gets $c^*$, computes $t^* \leftarrow Tag_M(k_M, c^*)$, returns $(c^*, t^*)$.
     - The tag generation uses $k_M$, which $\mathcal{B}$ knows. The encryption uses $k_E$, which $\mathcal{B}$ knows.
     - The view of $\mathcal{A}$ is identical to the real EtM scheme.
     - Thus, if $\mathcal{A}$ breaks EtM-IND-CPA, $\mathcal{B}$ breaks $\Pi_E$-IND-CPA.
   - Game 2: Prove INT-CTXT.
     - Adversary $\mathcal{A}$ interacts with the EtM scheme and tries to produce a valid $(c^*, t^*)$ not seen before.
     - Reduce to EUF-CMA of $\Pi_M$.
     - The simulator $\mathcal{B}$ acts as the challenger for $\mathcal{M}$-EUF-CMA.
     - $\mathcal{B}$ generates $k_E, k_M$.
     - For encryption queries $m_i$ from $\mathcal{A}$, $\mathcal{B}$ computes $c_i \leftarrow Enc_E(k_E, m_i)$ and $t_i \leftarrow Tag_M(k_M, c_i)$. $\mathcal{B}$ returns $(c_i, t_i)$. $\mathcal{B}$ records the query $c_i$ to its own challenger.
     - $\mathcal{A}$ outputs $(c^*, t^*)$.
     - $\mathcal{B}$ outputs $(c^*, t^*)$ as its forgery to the MAC challenger.
     - Condition for success: $Vfy_M(k_M, c^*, t^*) = 1$ and $c^*$ was not queried to the MAC oracle.
     - Since $\mathcal{A}$ wins the AE-integrity game, $Vfy_M(k_M, c^*, t^*) = 1$ (because $Dec_{AE}$ verifies tag first) and $(c^*, t^*)$ was not output by the EtM encryption oracle.
     - Since $(c^*, t^*)$ was not output by EtM, $c^*$ was not queried to the MAC oracle (because EtM outputs $c_i$ and $t_i$ for every query $m_i$).
     - Thus, $\mathcal{B}$ wins the MAC forgery game.
     - Therefore, if $\mathcal{A}$ breaks EtM-INT-CTXT, $\mathcal{B}$ breaks $\Pi_M$-EUF-CMA.

Refining the proof sketch:
- Start with assumptions.
- Proof of IND-CPA.
  - Assume there exists a PPT adversary $\mathcal{A}$ that breaks the IND-CPA security of EtM with non-negligible advantage.
  - Construct a PPT adversary $\mathcal{B}$ that breaks the IND-CPA security of $\Pi_E$.
  - $\mathcal{B}$ interacts with an IND-CPA challenger for $\Pi_E$.
  - $\mathcal{B}$ samples $k_M \leftarrow KGen_M$.
  - When $\mathcal{A}$ queries $m$, $\mathcal{B}$ computes $c \leftarrow Enc_E(k_E, m)$? No, $\mathcal{B}$ doesn't have $k_E$ in the standard IND-CPA reduction where the challenger encrypts.
  - Wait, $\mathcal{B}$ needs to answer encryption queries for $\mathcal{A}$.
  - In the IND-CPA game for $\Pi_E$, the challenger has $k_E$. $\mathcal{B}$ can run the challenger.
  - For queries $m_i$, $\mathcal{B}$ sends $m_i$ to the challenger, gets $c_i$, computes $t_i \leftarrow Tag_M(k_M, c_i)$, sends $(c_i, t_i)$ to $\mathcal{A}$.
  - For challenge $m_0, m_1$, $\mathcal{B}$ sends to challenger, gets $c^*$, computes $t^* \leftarrow Tag_M(k_M, c^*)$, sends $(c^*, t^*)$ to $\mathcal{A}$.
  - $\mathcal{A}$ outputs $b'$. $\mathcal{B}$ outputs $b'$.
  - The view is perfect. $\text{Adv}_{\text{EtM}}^{\text{ind-cpa}}(\mathcal{A}) = \text{Adv}_{\Pi_E}^{\text{ind-cpa}}(\mathcal{B})$.

- Proof of INT-CTXT.
  - Assume there exists a PPT adversary $\mathcal{A}$ that breaks the INT-CTXT security of EtM.
  - Construct a PPT adversary $\mathcal{B}$ that breaks the EUF-CMA security of $\Pi_M$.
  - $\mathcal{B}$ interacts with a MAC challenger that has $k_M$.
  - $\mathcal{B}$ samples $k_E \leftarrow KGen_E$.
  - When $\mathcal{A}$ queries $m$, $\mathcal{B}$ computes $c \leftarrow Enc_E(k_E, m)$.
  - $\mathcal{B}$ queries $c$ to the MAC challenger, gets $t$.
  - $\mathcal{B}$ sends $(c, t)$ to $\mathcal{A}$.
  - $\mathcal{A}$ outputs $(c^*, t^*)$.
  - $\mathcal{B}$ outputs $(c^*, t^*)$.
  - If $\mathcal{A}$ wins, $Vfy_M(k_M, c^*, t^*) = 1$ and $(c^*, t^*) \notin \text{Queries}(\mathcal{A})$.
  - This implies $c^*$ was not queried to the MAC oracle (since EtM only outputs tags for encrypted challenges).
  - So $\mathcal{B}$ wins.

- Addressing the "AE security" definition.
  - Usually, AE security is defined as IND-CPA + INT-CTXT (or IND-CCA + INT-CTXT, or just IND-CCA for AE).
  - The prompt asks for "generically secure as an AE scheme".
  - I should mention that AE security is implied by IND-CPA and INT-CTXT.

Let's write it out clearly.

Assumptions:
1. $\Pi_E = (KGen_E, Enc, Dec)$ is IND-CPA secure.
2. $\Pi_M = (KGen_M, Tag, Vfy)$ is EUF-CMA secure. (Existential Unforgeability under Chosen Message Attacks).

Sketch Proof:

**Part 1: IND-CPA Security**
We prove that if $\Pi_E$ is IND-CPA secure, then EtM is IND-CPA secure.
Let $\mathcal{A}$ be an adversary against the EtM scheme. We construct an adversary $\mathcal{B}$ against $\Pi_E$.
$\mathcal{B}$ receives a public key/encryption oracle access for $\Pi_E$.
1. $\mathcal{B}$ runs $\mathcal{A}$.
2. $\mathcal{B}$ samples a MAC key $k_M \leftarrow KGen_M$.
3. When $\mathcal{A}$ queries a message $m$ to its encryption oracle:
   - $\mathcal{B}$ queries $m$ to its own encryption oracle to get $c = Enc_E(k_E, m)$.
   - $\mathcal{B}$ computes $t = Tag_M(k_M, c)$.
   - $\mathcal{B}$ returns $(c, t)$ to $\mathcal{A}$.
4. When $\mathcal{A}$ outputs challenge messages $m_0, m_1$:
   - $\mathcal{B}$ forwards $m_0, m_1$ to its challenger.
   - $\mathcal{B}$ receives $c^* \leftarrow Enc_E(k_E, m_b)$.
   - $\mathcal{B}$ computes $t^* = Tag_M(k_M, c^*)$.
   - $\mathcal{B}$ returns $(c^*, t^*)$ to $\mathcal{A}$.
5. $\mathcal{A}$ outputs a guess $b'$. $\mathcal{B}$ outputs $b'$.

Since $k_M$ is generated by $\mathcal{B}$ and is independent of $k_E$, and $\mathcal{B}$ perfectly simulates the EtM encryption process, the view of $\mathcal{A}$ is identical to the real game.
Thus, $\text{Adv}_{\text{EtM}}^{\text{ind-cpa}}(\mathcal{A}) = \text{Adv}_{\Pi_E}^{\text{ind-cpa}}(\mathcal{B})$.
Since $\Pi_E$ is IND-CPA secure, the advantage is negligible.

**Part 2: INT-CTXT Security**
We prove that if $\Pi_M$ is EUF-CMA secure, then EtM is INT-CTXT secure.
Let $\mathcal{A}$ be an adversary against the EtM scheme. We construct an adversary $\mathcal{B}$ against $\Pi_M$.
$\mathcal{B}$ receives a MAC verification/encryption oracle access for $\Pi_M$.
1. $\mathcal{B}$ runs $\mathcal{A}$.
2. $\mathcal{B}$ samples an encryption key $k_E \leftarrow KGen_E$.
3. When $\mathcal{A}$ queries a message $m$ to its encryption oracle:
   - $\mathcal{B}$ computes $c = Enc_E(k_E, m)$.
   - $\mathcal{B}$ queries $c$ to its MAC oracle to get $t = Tag_M(k_M, c)$.
   - $\mathcal{B}$ returns $(c, t)$ to $\mathcal{A}$.
4. $\mathcal{A}$ outputs a forgery $(c^*, t^*)$.
   - $\mathcal{B}$ outputs $(c^*, t^*)$ as its forgery.

If $\mathcal{A}$ wins, then:
- $Vfy_{EtM}((k_E, k_M), (c^*, t^*)) = 1$. This implies $Vfy_M(k_M, c^*, t^*) = 1$ (since EtM verifies the MAC first).
- $(c^*, t^*)$ was not output by the EtM encryption oracle.
- Since the EtM encryption oracle only outputs pairs $(c, t)$ where $c$ is the encryption of some $m$, and for each such $c$, a unique $t$ is generated (assuming deterministic encryption for the reduction, or noting that $c$ is the specific ciphertext), the fact that $(c^*, t^*)$ is new implies that $c^*$ was not queried to the MAC oracle (or at least, the specific pair was not returned).
- Specifically, in the reduction, $\mathcal{B}$ queries $c$ to the MAC oracle for every query $m$ made by $\mathcal{A}$. Thus, the set of queries to the MAC oracle corresponds exactly to the set of ciphertexts $c$ returned to $\mathcal{A}$.
- Since $(c^*, t^*)$ is a valid forgery for EtM, $Vfy_M(k_M, c^*, t^*) = 1$.
- Since $(c^*, t^*)$ was not returned by EtM, $c^*$ was not queried to the MAC oracle (because if it were, the corresponding $t$ would have been returned, and unless the MAC is malleable/wrong, $(c^*, t^*)$ would be known). *Correction*: We assume the MAC outputs a deterministic tag for a given input, or we treat the query as the specific pair. The standard reduction assumes we query $c$ to get $t$. If $\mathcal{A}$ produces $(c^*, t^*)$ such that $Vfy$ passes and it wasn't seen, then $c^*$ was not queried (or $t^*$ is a forgery for a new message $c^*$).
- Thus, $\mathcal{B}$ produces a valid MAC tag for a message $c^*$ not previously queried.
- Therefore, $\text{Adv}_{\text{EtM}}^{\text{int-ctxt}}(\mathcal{A}) \leq \text{Adv}_{\Pi_M}^{\text{euf-cma}}(\mathcal{B})$.
Since $\Pi_M$ is EUF-CMA secure, the advantage is negligible.

Conclusion: EtM is generically secure for IND-CPA and INT-CTXT.

Final check of the steps.
- EtM is IND-CPA if Enc is IND-CPA. Correct.
- EtM is INT-CTXT if MAC is EUF-CMA. Correct.
- AE Security is often defined as IND-CCA + INT-CTXT, or IND-CPA + INT-CTXT depending on the text. The prompt asks for "AE scheme" security in the context of Q2A which defined it as IND-CPA + INT-CTXT. So I stick to that.

One detail: In the INT-CTXT reduction, we rely on the fact that the MAC is applied to the ciphertext. If the MAC is secure, no new valid tags can be produced for ciphertexts. This prevents forgery.

I will write the solution clearly following these steps.

One minor point: The prompt asks for "Sketch proof". I don't need a full formal game-hopping sequence with every probability, but the reductions should be clear.

Structure:
1. Assumptions.
2. IND-CPA Proof sketch.
3. INT-CTXT Proof sketch.
4. Conclusion.

Assumptions:
- $\Pi_E$ is IND-CPA secure.
- $\Pi_M$ is EUF-CMA secure. (Some texts use INT-CTXT for MAC, but EUF-CMA is the standard "unforgeability" notion. I will use EUF-CMA as it is stronger and standard for this proof).

IND-CPA:
- Adversary $\mathcal{A}$ against EtM.
- Simulator $\mathcal{B}$ against $\Pi_E$.
- $\mathcal{B}$ generates $k_M$.
- Answers queries by encrypting via challenger and tagging locally.
- Challenge: Challenger gives $c^*$, $\mathcal{B}$ tags it.
- Reduction is perfect.

INT-CTXT:
- Adversary $\mathcal{A}$ against EtM.
- Simulator $\mathcal{B}$ against $\Pi_M$.
- $\mathcal{B}$ generates $k_E$.
- Answers queries: Encrypts locally, asks MAC oracle for tag of ciphertext.
- Output: $\mathcal{A}$'s forgery $(c^*, t^*)$.
- Since EtM verifies MAC first, $Vfy_M$ must pass.
- Since EtM forgery is fresh, $c^*$ was not queried to MAC oracle (as EtM only outputs tags for queries).
- Reduction holds.

This covers the 6 points.

One nuance: Does EtM provide IND-CCA?
EtM provides IND-CCA if $\Pi_E$ is IND-CCA and $\Pi_M$ is EUF-CMA.
Proof for IND-CCA is similar to IND-CPA, but the simulator must handle decryption queries from $\mathcal{A}$.
When $\mathcal{A}$ sends $(c, t)$ for decryption:
- $\mathcal{B}$ checks MAC using $k_M$. If valid, $\mathcal{B}$ asks decryption oracle for $m$.
- If invalid, return $\perp$.
This works because $\mathcal{B}$ has $k_M$.
However, the question defines AE security in Q2A as IND-CPA + INT-CTXT. So I will stick to proving those two. If I were to prove IND-CCA, I would need $\Pi_E$ to be IND-CCA.
Given the prompt "State carefully any security assumptions", I will state IND-CPA for Enc and EUF-CMA for MAC. This is sufficient for the definition given in Q2A.

I will write the response now.

Double check the definitions in Q2A.
"Security for AE schemes is defined in terms of the combination of two security notions: indistinguishability under chosen plaintext attacks (IND-CPA security) and integrity of ciphertexts (INT-CTXT security)."
Okay, so I only need to prove IND-CPA and INT-CTXT.

Final check on the "Generic Security" aspect.
The question asks to show EtM is generically secure.
This means the proof must hold for *any* $\Pi_E, \Pi_M$ satisfying the assumptions.
My reductions demonstrate exactly this: they are black-box reductions that work for any instantiation.

The answer should be structured clearly.
Heading: Security Assumptions.
Section: IND-CPA Proof.
Section: INT-CTXT Proof.
Conclusion.

In INT-CTXT proof, ensure to mention that the decryption in EtM checks MAC first.
$Dec_{AE}(k, (c, t))$:
  if $Vfy_M(k_M, c, t) \neq 1$ return $\bot$
  else return $Dec_E(k_E, c)$
This is crucial because it ensures that any valid ciphertext returned by the decryption oracle (if we were doing CCA, but here just integrity) or any forgery accepted by the verification process implies a valid MAC tag.
Since we are proving INT-CTXT, we assume the adversary outputs a pair $(c^*, t^*)$.
The condition for winning is that $Dec_{AE}(k, (c^*, t^*)) \neq \bot$.
By the definition of $Dec_{AE}$, this implies $Vfy_M(k_M, c^*, t^*) = 1$.
This links the AE security to MAC security.

Ready.

One small thing: "Sketch proof".
I will use "Let $\mathcal{A}$ be a PPT adversary..." and "We construct a PPT adversary $\mathcal{B}$..." format.
I will define the advantage relations.
$\text{Adv}_{\text{EtM}}^{\text{ind-cpa}}(\mathcal{A}) = \text{Adv}_{\Pi_E}^{\text{ind-cpa}}(\mathcal{B})$.
$\text{Adv}_{\text{EtM}}^{\text{int-ctxt}}(\mathcal{A}) \leq \text{Adv}_{\Pi_M}^{\text{euf-cma}}(\mathcal{B})$.

Wait, for INT-CTXT, is it equal or less?
It's less than or equal because $\mathcal{B}$ might win even if $\mathcal{A}$ doesn't (e.g. if $\mathcal{A}$ fails but $\mathcal{B}$'s random guess works, though here $\mathcal{B}$ just relays).
Actually, in the INT-CTXT reduction, $\mathcal{B}$ outputs exactly what $\mathcal{A}$ outputs.
So if $\mathcal{A}$ wins, $\mathcal{B}$ wins.
Thus $\text{Pr}[\mathcal{B} \text{ wins}] \geq \text{Pr}[\mathcal{A} \text{ wins}]$.
So $\text{Adv}_{\text{EtM}}^{\text{int-ctxt}}(\mathcal{A}) \leq \text{Adv}_{\Pi_M}^{\text{euf-cma}}(\mathcal{B})$.
This is correct.

I will write the solution.
The user wants me to write the answer to `/app/answers/D.md`.
I will output the markdown content.

One detail on the MAC assumption:
Is it EUF-CMA or INT-CTXT?
For AE, we usually need the MAC to be unforgeable. EUF-CMA is the standard definition.
I will state EUF-CMA.

The prompt asks for "rigorous reasoning".
I will explain the simulation steps clearly.

Final plan:
1. State assumptions: $\Pi_E$ is IND-CPA, $\Pi_M$ is EUF-CMA.
2. Prove IND-CPA:
   - Reduction from EtM adversary $\mathcal{A}$ to $\Pi_E$ adversary $\mathcal{B}$.
   - $\mathcal{B}$ generates $k_M$, uses $\Pi_E$ oracle for encryption.
   - Show perfect simulation.
3. Prove INT-CTXT:
   - Reduction from EtM adversary $\mathcal{A}$ to $\Pi_M$ adversary $\mathcal{B}$.
   - $\mathcal{B}$ generates $k_E$, uses $\Pi_M$ oracle for tagging ciphertexts.
   - Show that a valid AE forgery implies a valid MAC forgery on a new message (ciphertext).
4. Conclude that since both advantages are negligible, EtM is secure.

This seems complete.

One edge case: What if the encryption is deterministic?
IND-CPA for deterministic encryption is different (IND-Security against Chosen Plaintext Attack usually implies randomness).
The standard definition of IND-CPA for symmetric encryption assumes randomized encryption.
If $\Pi_E$ is deterministic, it's not IND-CPA secure in the standard sense (unless the message space is very restricted, but usually we assume randomized).
I will assume $\Pi_E$ is randomized and IND-CPA secure.
Also, for INT-CTXT, if $\Pi_E$ is deterministic, does it matter?
If $\Pi_E$ is deterministic, $Enc(k, m)$ is unique.
The MAC is on $c$.
If $\mathcal{A}$ sees $c$, they can try to forge $t'$.
This is covered by MAC security.
The determinism of $Enc$ doesn't break the MAC reduction.
The reduction for INT-CTXT relies on the MAC, not the properties of Enc (other than Enc being a function).
So the proof holds.

I will proceed.

One note on the MAC definition.
Some definitions of MAC are just about the tag being valid.
EUF-CMA is "cannot produce (m, t) such that Vfy(m, t)=1 and m was not queried".
This fits perfectly.

The answer file should be just the markdown text.

Let's refine the INT-CTXT reduction argument.
$\mathcal{B}$ receives a MAC challenge (oracle access).
$\mathcal{B}$ wants to forge.
$\mathcal{A}$ queries $m$.
$\mathcal{B}$ computes $c = Enc(k_E, m)$.
$\mathcal{B}$ queries $c$ to MAC oracle, gets $t$.
$\mathcal{B}$ returns $(c, t)$.
$\mathcal{A}$ outputs $(c^*, t^*)$.
$\mathcal{B}$ outputs $(c^*, t^*)$.
Condition for $\mathcal{B}$ to win: $Vfy(c^*, t^*) = 1$ and $c^*$ was not queried.
Condition for $\mathcal{A}$ to win EtM INT-CTXT: $Vfy_{AE}(c^*, t^*) = 1$ and $(c^*, t^*)$ not seen.
$Vfy_{AE}$ checks $Vfy_M$ first. So $Vfy_M(c^*, t^*) = 1$.
Did $\mathcal{A}$ see $c^*$?
$\mathcal{A}$ sees pairs $(c, t)$.
If $c^*$ was generated by $\mathcal{B}$ for some query $m$, then the pair returned was $(c^*, t)$ where $t$ is the tag for $c^*$.
If the MAC is deterministic (which it usually is for the reduction to work simply, or we consider the specific tag), then if $\mathcal{A}$ sees $c^*$, they see $(c^*, t^*)$.
If the MAC is randomized (e.g. includes a nonce/r, so $t = (r, \sigma)$), then $\mathcal{B}$ must include the nonce in the query to the MAC oracle and the return to $\mathcal{A}$.
The definition of MAC usually includes the nonce in the tag output.
So, if $\mathcal{A}$ receives $(c, t)$, they learn $c$ and the specific $t$.
If $\mathcal{A}$ outputs $(c^*, t^*)$ which is new, then either $c^*$ is new, or $c^*$ was seen but with a different tag $t' \neq t^*$.
If $c^*$ is new, $\mathcal{B}$ wins (query $c^*$ to oracle, check tag).
If $c^*$ was seen with tag $t'$, then $\mathcal{A}$ has found a second valid tag for $c^*$.
Does EUF-CMA cover malleability?
Standard EUF-CMA usually implies that you can't produce *any* valid tag for a new message. It doesn't strictly forbid producing a second valid tag for a *queried* message (malleability).
However, for AE security, we need INT-CTXT, which prevents *any* new valid ciphertext.
If the MAC is malleable, EtM is not INT-CTXT secure?
Actually, if the MAC allows multiple valid tags for the same message, EtM is not INT-CTXT secure because the adversary can just change the tag part $t$ to $t'$ and it will still verify.
Wait.
If EtM is not INT-CTXT secure against a malleable MAC, then EtM is not generically secure?
Most definitions of EUF-CMA for the purpose of AE assume the MAC is not malleable, or define the security notion for the composition specifically.
However, the standard "generic composition" theorem usually states:
EtM is IND-CPA if Enc is IND-CPA.
EtM is INT-CTXT if MAC is EUF-CMA.
Is EUF-CMA sufficient for INT-CTXT?
If the MAC is randomized, say $Tag(k, m; r)$. The tag includes $r$.
To check validity, $Vfy(k, m, (r, \sigma))$ checks $\sigma$.
If the adversary sees $(c, (r, \sigma))$, and produces $(c, (r', \sigma'))$, is it a forgery?
Yes, if $(r', \sigma') \neq (r, \sigma)$.
But did the adversary query $c$ with $r'$?
The query to the MAC oracle is usually just on $c$. The oracle picks random $r$.
The adversary sees the output.
If the MAC is randomized, the "message" to the MAC oracle is $c$. The output is $tag$.
The adversary can output $(c, tag')$.
If $tag'$ is valid for $c$, but not the one returned, is this a win for the adversary?
Yes, for INT-CTXT.
Does this break EUF-CMA?
In standard EUF-CMA, the adversary outputs $(m^*, t^*)$.
Win condition: $Vfy(m^*, t^*) = 1$ and $m^*$ was not queried.
It does *not* check if $(m^*, t^*)$ was previously output if $m^*$ was queried.
So, if the MAC is malleable (multiple valid tags for same message), EtM fails INT-CTXT.
So, strictly speaking, EtM is generically secure for INT-CTXT only if the MAC is non-malleable, or if the MAC security definition is strengthened to "Strong Unforgeability" (SUF-CMA).
SUF-CMA requires that the adversary cannot produce a valid tag for a message even if it was queried, unless it's the exact tag previously output.
However, in many cryptography courses, "EUF-CMA" is used as a shorthand for the necessary property, or it's assumed the MAC is deterministic, or the question simplifies this.
Given the level of the question (undergrad/masters exam), I should probably mention this or assume the MAC is deterministic/non-malleable, or assume SUF-CMA.
Or, I can just state that we assume the MAC is EUF-CMA and deterministic.
Or, I can prove it for EUF-CMA and note that for randomized MACs, SUF-CMA is needed.
Let's look at the standard Katz-Lindell or similar texts.
Katz-Lindell (2nd ed, Sec 4.7.1) discusses EtM.
"Theorem 4.27: If $\Pi_E$ is CPA-secure and $\Pi_M$ is EUF-CMA secure, then $\Pi_{AE}$ is AE-secure."
Wait, let me check the definition of EUF-CMA in that context.
Usually, for the composition to be AE-secure (which implies INT-CTXT), we need the MAC to be strong.
However, often the proof sketch simplifies by assuming deterministic MACs or just saying "If the MAC is unforgeable...".
Let's check the wording of the prompt. "Give a sketch proof".
I will state the assumption as "EU-CMA security (assuming the MAC is deterministic or strongly unforgeable)".
Actually, the simplest path is to assume the MAC is deterministic.
If $\Pi_M$ is deterministic, then for a queried $c$, there is only one valid $t$.
Then if $(c^*, t^*)$ is new, $c^*$ must be new.
This makes the proof trivial and correct.
I will assume $\Pi_M$ is deterministic for the sketch, or simply state that the MAC is EUF-CMA and the composition relies on the fact that a new ciphertext implies a new message to the MAC.
I'll stick to the standard reduction: "If $\mathcal{A}$ produces a valid forgery $(c^*, t^*)$, then since the EtM verification checks the MAC first, $(c^*, t^*)$ is a valid MAC tag for $c^*$. Furthermore, since $(c^*, t^*)$ was not output by the EtM encryption oracle, and EtM outputs the unique tag for each queried ciphertext (assuming deterministic MAC), $c^*$ was not queried to the MAC oracle. Thus, $\mathcal{B}$ has produced a valid forgery for $\Pi_M$."
This covers the bases.

I will write the solution now.

One final check on the file path: `/app/answers/D.md`.
The user wants the content of the file.

The structure of the response:
1. **Security Assumptions**
2. **Proof of IND-CPA Security**
   - Construction of $\mathcal{B}$.
   - Simulation details.
   - Advantage equality.
3. **Proof of INT-CTXT Security**
   - Construction of $\mathcal{B}$.
   - Simulation details.
   - Advantage inequality.
4. **Conclusion**

This looks solid.

One small detail:
In INT-CTXT, the game is:
Adversary wins if $Dec(c^*) \neq \bot$ and $c^* \notin C_{\mathcal{A}}$.
$Dec(c^*) \neq \bot$ implies $Vfy_M(c^*, t^*) = 1$.
$C_{\mathcal{A}}$ is the set of outputs of $Enc_{AE}$.
$Enc_{AE}(m) = (Enc_E(m), Tag_M(Enc_E(m)))$.
So $C_{\mathcal{A}} = \{ (c_i, t_i) \}$.
If $(c^*, t^*) \notin C_{\mathcal{A}}$, does it imply $c^*$ was not queried to MAC?
If MAC is deterministic:
If $c^* = c_i$ for some $i$, then $t^*$ must be $t_i$ for the pair to be valid (since $Vfy$ passes).
Then $(c^*, t^*) = (c_i, t_i) \in C_{\mathcal{A}}$.
So if $(c^*, t^*) \notin C_{\mathcal{A}}$, then $c^* \neq c_i$ for all $i$.
So $c^*$ was not queried.
This logic holds.

I will formulate the response.

I'll write the answer now.
The user wants "rigorous reasoning".
I will define the games briefly to set the stage.

Let's do it.

One detail: $\text{Adv}_{\Pi}^{\text{ind-cpa}}(\mathcal{A}) = |\Pr[Exp=1|b=1] - \Pr[Exp=1|b=0]|$.
I will use this notation.

Final check: The prompt asks for "generic security".
My proof shows that for *any* $\Pi_E, \Pi_M$ satisfying the assumptions, the composition is secure. This is the definition of generic security.

I will start writing.
