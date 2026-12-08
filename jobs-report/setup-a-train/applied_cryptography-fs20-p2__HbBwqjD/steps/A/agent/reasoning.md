The problem asks for definitions of two security notions for Authenticated Encryption (AE) schemes: IND-CPA (indistinguishability under chosen plaintext attacks) and INT-CTXT (integrity of ciphertexts).
For each, I need to define the adversary's advantage and state what it means for an AE scheme to be secure in terms of resources consumed.

Let's recall the standard definitions from Bellare and Rogaway, or modern AE definitions (like the one from Bellare, Hoang, and Neuenfels 2018, or Katz and Lindell).

IND-CPA for AE (often just called privacy):
- Adversary $\mathcal{A}$ has access to encryption oracle $\mathcal{E}_k(\cdot)$.
- $\mathcal{A}$ outputs two equal-length messages $m_0, m_1$.
- Challenger picks $b \in \{0, 1\}$, computes $c = \mathcal{E}_k(m_b)$, returns $c$ to $\mathcal{A}$.
- $\mathcal{A}$ outputs $b'$.
- Advantage: $\text{Adv}_{\Pi}^{\text{ind-cpa}}(\mathcal{A}) = |\Pr[b' = b] - 1/2|$. Or sometimes $2 \cdot |\Pr[b' = b] - 1/2|$. Usually $|\Pr[\text{Exp}_1 = 1] - \Pr[\text{Exp}_0 = 1]|$.
- AE is IND-CPA secure if this advantage is negligible for all efficient adversaries.

INT-CTXT for AE (often called integrity/authenticity):
- Adversary $\mathcal{A}$ has access to encryption oracle $\mathcal{E}_k(\cdot)$.
- $\mathcal{A}$ outputs a ciphertext $c^* = (n, c)$ (or just $c$ if nonce is implicit, but let's assume general AE with associated data and nonce, or just standard encryption). Let's stick to standard encryption for simplicity, or mention nonce/AAD if needed. The problem says "AE schemes", usually nonce-based. Let's define it generally.
- $\mathcal{A}$ wins if it outputs $c^*$ such that $\mathcal{D}_k(c^*)$ returns a valid message (i.e., not $\perp$) and $c^*$ was never returned by the encryption oracle (or never submitted to decryption, depending on the exact definition. INT-CTXT usually means the ciphertext was never queried to the encryption oracle).
- Advantage: $\text{Adv}_{\Pi}^{\text{int-ctxt}}(\mathcal{A}) = \Pr[\mathcal{A} \text{ wins}]$.
- AE is INT-CTXT secure if this probability is negligible for all efficient adversaries.

Wait, the prompt says "Security for AE schemes is defined in terms of the combination of two security notions: indistinguishability under chosen plaintext attacks (IND-CPA security) and integrity of ciphertexts (INT-CTXT security). Give definitions of these two security notions... define the adversary’s advantage, and state what it means for an AE scheme to be secure in terms of the resources consumed by the adversary."

Let's structure the answer clearly.

For IND-CPA:
- Define the game.
- Adversary queries $\mathcal{E}_k(\cdot)$ on messages of its choice.
- Outputs $m_0, m_1$ of equal length.
- Gets $c \leftarrow \mathcal{E}_k(m_b)$ for random $b$.
- Outputs $b'$.
- Advantage: $\text{Adv}^{\text{ind-cpa}}_{\Pi}(\mathcal{A}) = | \Pr[\mathcal{A}^{\mathcal{E}_k(\cdot)}(1^\lambda) \Rightarrow 1] - \Pr[\mathcal{A}^{\mathcal{E}_k(\cdot)}(1^\lambda) \Rightarrow 0] |$ (if we define experiment based on $b$), or $|\Pr[b'=b] - 1/2|$. I'll use the standard distinguisher advantage: $\text{Adv}^{\text{ind-cpa}}_{\Pi}(\mathcal{A}) = 2 \cdot |\Pr[\text{Exp}_1 = 1] - \Pr[\text{Exp}_0 = 1]|$ or just $|\Pr[b'=b] - 1/2|$. I'll stick to $|\Pr[b'=b] - 1/2|$ or the difference in probabilities of outputting 1 in the two games. Actually, Bellare-Rogaway defines advantage as $|\Pr[\text{Exp}_1 = 1] - \Pr[\text{Exp}_0 = 1]|$. Let's just write it clearly.
- Security: For all PPT adversaries $\mathcal{A}$, $\text{Adv}^{\text{ind-cpa}}_{\Pi}(\mathcal{A})$ is negligible. The resources are the number of encryption queries and the running time of $\mathcal{A}$.

For INT-CTXT:
- Define the game.
- Adversary $\mathcal{A}$ has access to $\mathcal{E}_k(\cdot)$.
- $\mathcal{A}$ may also have access to $\mathcal{D}_k(\cdot)$? Usually INT-CTXT doesn't require decryption oracle, just encryption. But sometimes it's defined with decryption oracle to prevent trivial wins (though for INT-CTXT, the condition is usually "never queried to $\mathcal{E}_k$"). I'll stick to the standard: $\mathcal{A}$ outputs $(n, c)$. Wins if $\mathcal{D}_k(n, c) \neq \perp$ and $(n, c)$ was not returned by $\mathcal{E}_k$.
- Advantage: $\text{Adv}^{\text{int-ctxt}}_{\Pi}(\mathcal{A}) = \Pr[\mathcal{A} \text{ wins}]$.
- Security: For all PPT $\mathcal{A}$, advantage is negligible. Resources: encryption queries, decryption queries (if any), time.

Let's refine the definitions to be rigorous.

IND-CPA Game for AE scheme $\Pi = (\text{Gen}, \text{Enc}, \text{Dec})$:
1. $k \leftarrow \text{Gen}(1^\lambda)$.
2. $\mathcal{A}$ is given access to encryption oracle $\mathcal{E}_k(\cdot)$. $\mathcal{A}$ may make adaptive queries $m_i$ and receives $c_i \leftarrow \text{Enc}_k(m_i)$.
3. $\mathcal{A}$ outputs two messages $m_0, m_1$ of equal length.
4. Challenger picks $b \xleftarrow{\$} \{0, 1\}$, computes $c^* \leftarrow \text{Enc}_k(m_b)$, and gives $c^*$ to $\mathcal{A}$.
5. $\mathcal{A}$ outputs $b'$.
6. $\mathcal{A}$ wins if $b' = b$.
Advantage: $\text{Adv}^{\text{ind-cpa}}_{\Pi}(\mathcal{A}) = | \Pr[b' = b] - 1/2 |$.
AE is IND-CPA secure if for all PPT adversaries $\mathcal{A}$, $\text{Adv}^{\text{ind-cpa}}_{\Pi}(\mathcal{A})$ is negligible in $\lambda$. This means no adversary can distinguish encryptions of two chosen messages with probability significantly better than random guessing, within a reasonable number of encryption queries and time.

INT-CTXT Game:
1. $k \leftarrow \text{Gen}(1^\lambda)$.
2. $\mathcal{A}$ is given access to encryption oracle $\mathcal{E}_k(\cdot)$.
3. $\mathcal{A}$ outputs a candidate ciphertext $c^*$ (and associated nonce/AAD if applicable).
4. $\mathcal{A}$ wins if $\text{Dec}_k(c^*) \neq \perp$ and $c^*$ was never returned by the encryption oracle $\mathcal{E}_k(\cdot)$.
Advantage: $\text{Adv}^{\text{int-ctxt}}_{\Pi}(\mathcal{A}) = \Pr[\mathcal{A} \text{ wins}]$.
AE is INT-CTXT secure if for all PPT adversaries $\mathcal{A}$, $\text{Adv}^{\text{int-ctxt}}_{\Pi}(\mathcal{A})$ is negligible. This means no efficient adversary can produce a valid ciphertext that was not previously generated by the encryption oracle.

Wait, sometimes INT-CTXT allows decryption queries? The prompt says "generic composition to achieve it", which often refers to Encrypt-then-MAC or similar. The standard definitions (e.g., Katz-Lindell or Bellare-Rogaway) usually define INT-CTXT without decryption oracle, or with it but the winning condition is that the ciphertext was never queried to encryption. I'll stick to the simpler one without decryption oracle, or mention that decryption oracle access doesn't change the definition much, but standard INT-CTXT just requires producing a fresh valid ciphertext.

Actually, in many textbooks (like Katz & Lindell, 2nd ed, Sec 4.9), INT-CTXT is defined as:
Adversary has access to encryption oracle. Outputs $c^*$. Wins if $\mathcal{D}_k(c^*) \neq \perp$ and $c^*$ was never returned by $\mathcal{E}_k$.
Advantage is $\Pr[\text{win}]$.
Security means this probability is negligible for all PPT adversaries.

I will write out the definitions clearly with games, advantages, and security statements. I'll also mention the resources (number of queries, running time).

Let's draft the response.

# Problem 2A Answer

## IND-CPA Security (Indistinguishability under Chosen Plaintext Attacks)

**Game Definition:**
Let $\Pi = (\text{Gen}, \text{Enc}, \text{Dec})$ be an Authenticated Encryption scheme operating over a security parameter $\lambda$. The IND-CPA game between a challenger and a probabilistic polynomial-time (PPT) adversary $\mathcal{A}$ proceeds as follows:
1. **Key Generation:** The challenger generates a key $k \leftarrow \text{Gen}(1^\lambda)$.
2. **Encryption Queries:** $\mathcal{A}$ may submit an adaptive sequence of plaintext queries $m_1, m_2, \dots, m_q$ to an encryption oracle $\mathcal{E}_k(\cdot)$. The challenger computes $c_i \leftarrow \text{Enc}_k(m_i)$ for each query and returns $c_i$ to $\mathcal{A}$.
3. **Challenge:** $\mathcal{A}$ outputs two distinct messages $m_0, m_1 \in \{0,1\}^*$ of equal length. The challenger flips a fair coin $b \xleftarrow{\$} \{0, 1\}$, computes the challenge ciphertext $c^* \leftarrow \text{Enc}_k(m_b)$, and sends $c^*$ to $\mathcal{A}$.
4. **Guess:** $\mathcal{A}$ outputs a guess bit $b'$.
5. **Winning Condition:** $\mathcal{A}$ wins the game if $b' = b$.

**Adversary's Advantage:**
The advantage of $\mathcal{A}$ in breaking the IND-CPA security of $\Pi$ is defined as:
$$ \text{Adv}^{\text{ind-cpa}}_{\Pi}(\mathcal{A}) = \left| \Pr[b' = b] - \frac{1}{2} \right| $$
Alternatively, if we denote $\text{Exp}_b$ as the experiment where $b$ is the hidden bit, this can be written as $\frac{1}{2} | \Pr[\text{Exp}_1 = 1] - \Pr[\text{Exp}_0 = 1] |$.

**Security Definition:**
$\Pi$ is said to be IND-CPA secure if for every PPT adversary $\mathcal{A}$, $\text{Adv}^{\text{ind-cpa}}_{\Pi}(\mathcal{A})$ is negligible in the security parameter $\lambda$. In terms of resources, this means that no adversary running in polynomial time and making a polynomial number of encryption queries can distinguish the encryption of two chosen plaintexts with probability significantly better than random guessing.

---

## INT-CTXT Security (Integrity of Ciphertexts)

**Game Definition:**
Let $\Pi = (\text{Gen}, \text{Enc}, \text{Dec})$ be an AE scheme. The INT-CTXT game between a challenger and a PPT adversary $\mathcal{A}$ proceeds as follows:
1. **Key Generation:** The challenger generates a key $k \leftarrow \text{Gen}(1^\lambda)$.
2. **Encryption Queries:** $\mathcal{A}$ has access to an encryption oracle $\mathcal{E}_k(\cdot)$. $\mathcal{A}$ may query the oracle on messages of its choice and receive the corresponding ciphertexts. Let $C_{\mathcal{A}}$ be the set of all ciphertexts returned by the encryption oracle during the interaction.
3. **Forgery:** $\mathcal{A}$ outputs a candidate ciphertext $c^*$ (and associated nonce/AAD, if applicable).
4. **Winning Condition:** $\mathcal{A}$ wins if the decryption algorithm accepts $c^*$ (i.e., $\text{Dec}_k(c^*) \neq \perp$) and $c^* \notin C_{\mathcal{A}}$. That is, $\mathcal{A}$ produces a valid ciphertext that was never previously output by the encryption oracle.

**Adversary's Advantage:**
The advantage of $\mathcal{A}$ in breaking the INT-CTXT security of $\Pi$ is simply the probability that $\mathcal{A}$ wins the game:
$$ \text{Adv}^{\text{int-ctxt}}_{\Pi}(\mathcal{A}) = \Pr[\mathcal{A} \text{ wins}] $$

**Security Definition:**
$\Pi$ is said to be INT-CTXT secure if for every PPT adversary $\mathcal{A}$, $\text{Adv}^{\text{int-ctxt}}_{\Pi}(\mathcal{A})$ is negligible in $\lambda$. In terms of resources, this implies that no efficient adversary, even after observing a polynomial number of legitimate ciphertexts, can produce a single new, valid ciphertext with non-negligible probability.

*(Note: Some definitions of INT-CTXT may grant the adversary access to a decryption oracle as well, but the winning condition strictly requires the forgery to be a ciphertext not previously returned by the encryption oracle. The core security notion remains the infeasibility of producing a fresh, valid ciphertext.)*

---

This covers definitions, advantages, and security statements with resource constraints (PPT, polynomial queries). It's concise and rigorous. I will format it nicely in Markdown.
Check if any detail is missing. "state what it means for an AE scheme to be secure in terms of the resources consumed by the adversary." -> I explicitly stated "no PPT adversary making a polynomial number of encryption queries...". That fits.
I'll output exactly this.
One minor point: sometimes IND-CPA advantage is defined as $|\Pr[b'=b] - 1/2|$, sometimes as $2 \cdot |\Pr[b'=b] - 1/2|$. Both are fine, I'll stick to the standard $|\Pr[b'=b] - 1/2|$ or the difference of probabilities in two experiments. I'll use the difference of probabilities in two experiments $\text{Exp}_0$ and $\text{Exp}_1$ where $\mathcal{A}$ outputs 1, which is very standard: $\text{Adv} = |\Pr[\text{Exp}_1 = 1] - \Pr[\text{Exp}_0 = 1]|$. I'll write it clearly.

Let's adjust the advantage definition slightly to match the standard indistinguishability game notation:
$\text{Adv}^{\text{ind-cpa}}_{\Pi}(\mathcal{A}) = |\Pr[\text{Exp}_1^{\mathcal{A}} = 1] - \Pr[\text{Exp}_0^{\mathcal{A}} = 1]|$.
This avoids the $1/2$ factor confusion and is standard in crypto literature (e.g., Katz-Lindell).

For INT-CTXT, advantage is $\Pr[\text{Forge}]$.

Everything looks solid.
I will generate the response now. 
Structure:
- Heading for IND-CPA
- Game steps
- Advantage formula
- Security statement with resources
- Heading for INT-CTXT
- Game steps
- Advantage formula
- Security statement with resources
All in Markdown. LaTeX math.
Ready. 
Output matches response. 
Proceeds. 
(Self-Correction/Verification during thought)
Wait, should I include Associated Data (AAD) and Nonces? The problem says "AE schemes", which typically implies nonce-based. I will mention "and nonces/associated data if applicable" in the INT-CTXT part to be precise, but keep the definition simple for clarity, as generic composition often abstracts away these details unless specified. I'll add a brief note that for nonce-based AE, the adversary must not repeat nonces, but for the sake of standard definitions, we assume unique nonces are provided or the scheme is nonce-respecting. Actually, it's safer to stick to the standard encryption-only definition or explicitly state the nonce/AAD handling. I'll just say "ciphertext $c^*$ (possibly including nonce and AAD)" to cover bases.

The prompt asks for "rigorous reasoning for each claim, as in a written exam."
I will ensure the language is formal.

Final check of the text:
- Defines IND-CPA game.
- Defines advantage.
- Defines security (negligible advantage for PPT adversaries with poly queries/time).
- Defines INT-CTXT game.
- Defines advantage.
- Defines security.
Matches all requirements.
Output matches. 
Proceeds. 
[Output Generation] -> *Proceeds*
