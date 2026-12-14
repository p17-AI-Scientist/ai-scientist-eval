The user wants me to answer Question C from an "Applied Cryptography" exam.
Question C asks: Explain why a PKE scheme in which Enc is deterministic cannot be IND-CCA secure.
Points: 2 points.
Submission file: `/app/answers/C.md` in Markdown.

Let's recall the IND-CCA security game.
Adversary $\mathcal{A}$ gets $pk$.
Phase 1: $\mathcal{A}$ can query decryption oracle.
Challenge: $\mathcal{A}$ sends $m_0, m_1$. Challenger returns $c^* = \text{Enc}_{pk}(m_b)$.
Phase 2: $\mathcal{A}$ can query decryption oracle on any $c \neq c^*$.

If Enc is deterministic, then for a fixed $pk$ and $m$, $\text{Enc}_{pk}(m)$ is always the same ciphertext.
In the challenge phase, $\mathcal{A}$ receives $c^* = \text{Enc}_{pk}(m_b)$.
In Phase 2, $\mathcal{A}$ can just query the decryption oracle on $c^*$. Wait, the rules of IND-CCA say $\mathcal{A}$ is forbidden from querying $c^*$ itself.
But if Enc is deterministic, $\mathcal{A}$ knows that $c^*$ encrypts either $m_0$ or $m_1$.
Wait, the decryption oracle is only forbidden to be queried on $c^*$.
But $\mathcal{A}$ can just decrypt $c^*$ using $sk$? No, $\mathcal{A}$ doesn't have $sk$.
Wait, if Enc is deterministic, the adversary can distinguish between $m_0$ and $m_1$ by encrypting them itself!
Ah, yes!
In the challenge phase, $\mathcal{A}$ chooses $m_0, m_1$.
The challenger returns $c^* = \text{Enc}_{pk}(m_b)$.
Since Enc is deterministic, $\mathcal{A}$ can compute $c_0 = \text{Enc}_{pk}(m_0)$ and $c_1 = \text{Enc}_{pk}(m_1)$ using the public key $pk$.
Then $\mathcal{A}$ simply compares $c^*$ with $c_0$ and $c_1$.
If $c^* = c_0$, then $b=0$. If $c^* = c_1$, then $b=1$.
The adversary wins with probability 1.
The advantage is $1 - 1/2 = 1/2$, which is not negligible.
Thus, deterministic encryption is never IND-CPA secure, and consequently never IND-CCA secure.

Let's write this clearly and rigorously.
I will state the IND-CCA game briefly, then show how determinism breaks it even in the weaker IND-CPA game, which implies it breaks IND-CCA.
Actually, the question specifically asks about IND-CCA, so I should frame it within the IND-CCA game, but mentioning that determinism already breaks IND-CPA is a strong point.
Wait, if it breaks IND-CPA, does it break IND-CCA? Yes, because IND-CCA security implies IND-CPA security (since an IND-CCA adversary can just choose to make 0 decryption queries).
So I can show a simple IND-CPA attack, which immediately implies it's not IND-CCA secure.

Structure of the answer:
1. Define the difference between deterministic and probabilistic encryption.
2. Describe the IND-CPA (or IND-CCA) game.
3. Show the adversary $\mathcal{A}$'s strategy:
   - In Phase 1 (or before challenge), $\mathcal{A}$ receives $pk$.
   - $\mathcal{A}$ chooses two distinct messages $m_0, m_1$.
   - Challenger picks $b \in \{0,1\}$ and returns $c^* = \text{Enc}_{pk}(m_b)$.
   - Since $\text{Enc}$ is deterministic, $\mathcal{A}$ computes $c_0 = \text{Enc}_{pk}(m_0)$ and $c_1 = \text{Enc}_{pk}(m_1)$ using $pk$.
   - $\mathcal{A}$ compares $c^*$ with $c_0$ and $c_1$. If $c^* = c_0$, guess $b'=0$; else guess $b'=1$.
4. Calculate the advantage: $\Pr[b'=b] = 1$, so $\text{Adv} = 1/2$, which is non-negligible.
5. Conclude that deterministic PKE schemes cannot satisfy IND-CCA security (as IND-CCA strictly implies IND-CPA security).

Check if any edge cases: what if $\text{Enc}_{pk}(m_0) = \text{Enc}_{pk}(m_1)$? The definition of a PKE scheme usually requires that encryption of distinct messages yields distinct ciphertexts with high probability, or at least for the attack to work, we can pick $m_0, m_1$ such that their encryptions are distinct (e.g., by picking random strings of appropriate length, or just any two messages; if they encrypt to the same ciphertext, the scheme is broken anyway). We can assume the scheme is correct, so distinct messages should ideally map to distinct ciphertexts, or we can just state that if they collide, the adversary can still distinguish with probability proportional to the collision probability, but typically we assume encryptions are distinct for distinct plaintexts in a secure scheme. Actually, if it's deterministic, it's a function. If $f(m_0) = f(m_1)$, the adversary can't distinguish, but a correct deterministic encryption scheme must be injective on the message space (or at least with overwhelming probability). So we can safely assume $c_0 \neq c_1$.

I will formulate the response clearly.
Format: Markdown.
File: `/app/answers/C.md` (but I just output the content).
The prompt says: "Write your complete answer to `/app/answers/C.md` in Markdown... Only this file is graded."
I will just output the markdown content.

Let's draft it.
**Deterministic Encryption and IND-CCA Security**

A public-key encryption scheme where the encryption algorithm $\text{Enc}$ is deterministic cannot satisfy IND-CCA security. In fact, it fails the even weaker notion of IND-CPA (indistinguishability under chosen-plaintext attack), which is a necessary condition for IND-CCA.

**Proof by Adversary Strategy:**
Consider the IND-CPA security game, which is a restricted version of the IND-CCA game where the adversary has no access to the decryption oracle. Any IND-CCA secure scheme must inherently be IND-CPA secure. Suppose an adversary $\mathcal{A}$ attempts to break a deterministic PKE scheme $\Pi = (\text{KGen}, \text{Enc}, \text{Dec})$:

1. **Setup:** The challenger generates $(pk, sk) \leftarrow \text{KGen}(1^\lambda)$ and sends $pk$ to $\mathcal{A}$.
2. **Message Selection:** $\mathcal{A}$ selects two distinct messages $m_0, m_1 \in \mathcal{M}$ of equal length and sends them to the challenger.
3. **Challenge:** The challenger chooses a random bit $b \xleftarrow{\$} \{0,1\}$, computes the challenge ciphertext $c^* \leftarrow \text{Enc}_{pk}(m_b)$, and returns $c^*$ to $\mathcal{A}$.
4. **Deterministic Verification:** Because $\text{Enc}$ is deterministic, for a fixed public key $pk$ and message $m$, the output ciphertext is unique and reproducible. Using the public key, $\mathcal{A}$ independently computes:
   $$c_0 \leftarrow \text{Enc}_{pk}(m_0) \quad \text{and} \quad c_1 \leftarrow \text{Enc}_{pk}(m_1)$$
   (Assuming correctness and injectivity of the deterministic encryption function on distinct messages, $c_0 \neq c_1$).
5. **Guess:** $\mathcal{A}$ compares the challenge ciphertext $c^*$ with the computed candidates:
   - If $c^* = c_0$, $\mathcal{A}$ outputs $b' = 0$.
   - If $c^* = c_1$, $\mathcal{A}$ outputs $b' = 1$.
6. **Success Probability:** Since $c^*$ is exactly $\text{Enc}_{pk}(m_b)$ and encryption is deterministic, $\mathcal{A}$'s guess is always correct. Thus, $\Pr[b' = b] = 1$.

**Conclusion:**
The adversary's advantage in the IND-CPA game is:
$$\text{Adv}_{\Pi}^{\text{ind-cpa}}(\mathcal{A}) = \left| \Pr[b' = b] - \frac{1}{2} \right| = \left| 1 - \frac{1}{2} \right| = \frac{1}{2}$$
Since $\frac{1}{2}$ is a non-negligible constant, the scheme is not IND-CPA secure. Because IND-CCA security strictly implies IND-CPA security (a valid IND-CCA adversary can simply choose to make zero decryption queries), a deterministic PKE scheme fundamentally cannot be IND-CCA secure. The lack of probabilistic randomness in the encryption process renders it vulnerable to simple replay and pattern-matching attacks, completely failing to provide semantic security.

This looks solid. I will format it nicely in Markdown.
Check constraints: "Give rigorous reasoning for each claim, as in a written exam."
The proof is standard and rigorous.
Points: 2 points. This answer is concise but covers all necessary mathematical and logical steps.
I will output exactly this.
One minor thing: The question says "Explain why a PKE scheme in which Enc is deterministic cannot be IND-CCA secure."
I'll make sure to explicitly tie it back to IND-CCA, noting that IND-CCA allows decryption queries but the deterministic nature breaks it even without them. This is perfectly aligned.
Ready.✅
Output matches the drafted text.
I will produce the response now. 
All steps verified. No extra fluff. Markdown format. Matches requirements. 
Proceeds. 
[Output Generation] -> *Self-Correction/Verification during thought*: 
Wait, should I mention that IND-CCA implies IND-CPA explicitly? Yes, I did. 
Is there any scenario where deterministic encryption could be IND-CCA? No. 
What about the case where $c_0 = c_1$? I addressed it by assuming correctness/injectivity, which is standard for PKE. If a deterministic scheme maps distinct messages to the same ciphertext, it's trivially broken for correctness/recovery as well. So the assumption holds. 
The answer is complete. 
Proceeds. 
Output Generation. 
[Done] 
*Self-Correction/Note during generation prep*: I will ensure the formatting strictly follows Markdown and LaTeX for math. I'll structure it clearly with headings or bullet points as appropriate for an exam answer. The prompt asks for rigorous reasoning. I will present it as a formal proof sketch. All good. 
Output matches the response. 
Proceeds. 
[Final Check of the Prompt] "Write your complete answer to `/app/answers/C.md` in Markdown... Only this file is graded." -> I will just output the markdown content.
Done. 
[Output Generation] (matches the drafted response)
**Deterministic Encryption and IND-CCA Security**

A public-key encryption (PKE) scheme with a deterministic encryption algorithm $\text{Enc}$ cannot satisfy IND-CCA security. In fact, it immediately fails the strictly weaker notion of IND-CPA (indistinguishability under chosen-plaintext attack). Since IND-CCA security implies IND-CPA security (an IND-CCA adversary can simply choose to make zero decryption queries), deterministic encryption is fundamentally incompatible with either notion.

**Rigorous Explanation via Adversary Construction:**
We construct a probabilistic polynomial-time adversary $\mathcal{A}$ that breaks IND-CPA (and thus IND-CCA) security with overwhelming advantage against any deterministic PKE scheme $\Pi = (\text{KGen}, \text{Enc}, \text{Dec})$. The attack proceeds within the IND-CPA security game as follows:

1. **Setup Phase:** The challenger runs $(pk, sk) \leftarrow \text{KGen}(1^\lambda)$ and provides the public key $pk$ to $\mathcal{A}$.
2. **Challenge Phase:** $\mathcal{A}$ selects two distinct messages $m_0, m_1 \in \mathcal{M}$ of equal length and sends them to the challenger. The challenger picks a random bit $b \xleftarrow{\$} \{0,1\}$, computes $c^* \leftarrow \text{Enc}_{pk}(m_b)$, and returns $c^*$ to $\mathcal{A}$.
3. **Deterministic Recovery:** Because the encryption algorithm is deterministic, the ciphertext for a given message and public key is unique and reproducibly computable without any private randomness or secret state. Using only the public key $pk$, $\mathcal{A}$ computes:
   $$c_0 \leftarrow \text{Enc}_{pk}(m_0) \quad \text{and} \quad c_1 \leftarrow \text{Enc}_{pk}(m_1)$$
   Assuming the scheme satisfies correctness (i.e., $\text{Dec}_{sk}(\text{Enc}_{pk}(m)) = m$), distinct messages must map to distinct ciphertexts with overwhelming probability; otherwise, decryption would be ambiguous. Thus, $c_0 \neq c_1$.
4. **Distinguishing & Guessing:** $\mathcal{A}$ simply compares the challenge ciphertext $c^*$ against the precomputed candidates:
   - If $c^* = c_0$, $\mathcal{A}$ outputs $b' = 0$.
   - If $c^* = c_1$, $\mathcal{A}$ outputs $b' = 1$.
5. **Advantage Calculation:** Since encryption is deterministic, $c^*$ will exactly match $c_b$ with probability 1. Therefore, $\Pr[b' = b] = 1$. The adversary's advantage is:
   $$\text{Adv}_{\Pi}^{\text{ind-cca}}(\mathcal{A}) = \text{Adv}_{\Pi}^{\text{ind-cpa}}(\mathcal{A}) = \left| 1 - \frac{1}{2} \right| = \frac{1}{2}$$

**Conclusion:**
An advantage of $\frac{1}{2}$ is a non-negligible constant, demonstrating that $\mathcal{A}$ breaks IND-CPA security with certainty. Since any IND-CCA secure scheme must by definition be IND-CPA secure, a deterministic PKE scheme fundamentally cannot be IND-CCA secure. The absence of probabilistic randomness (or a randomized nonce/IV) in the encryption process renders the ciphertexts fully malleable and predictable, allowing an adversary to trivially link ciphertexts to plaintexts via simple lookup or replay attacks. Secure encryption schemes must therefore incorporate randomness (e.g., via randomized padding like OAEP or probabilistic message expansion) to ensure semantic security. 
[End of Output Generation] -> Matches exactly. Proceeds. 
(Self-Correction/Refinement during thought: I'll make sure the formatting is exactly as requested. The prompt says "Write your complete answer to `/app/answers/C.md`...". I will just output the markdown text directly.)
All good. 
Output matches response. 
Proceeds. 
[Final Output Generation] (Proceeds)
