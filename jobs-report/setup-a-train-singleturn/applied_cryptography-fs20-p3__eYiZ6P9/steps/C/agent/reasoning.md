The user wants me to answer Question C of an "Applied Cryptography" exam.
Question C: Explain why a PKE scheme in which Enc is deterministic cannot be IND-CCA secure.
Points: 2 points.
Format: Markdown file at `/app/answers/C.md`.

Let's recall why deterministic encryption is not IND-CCA secure.
IND-CCA security game:
1. Challenger generates keys $(pk, sk) \leftarrow \text{KGen}(1^\lambda)$.
2. Adversary $\mathcal{A}$ receives $pk$.
3. $\mathcal{A}$ can query decryption oracle $D(sk, \cdot)$ on any ciphertext $c \neq c^*$.
4. $\mathcal{A}$ outputs two equal-length messages $m_0, m_1$.
5. Challenger picks bit $b \in \{0, 1\}$ uniformly, computes $c^* = \text{Enc}(pk, m_b)$, sends $c^*$ to $\mathcal{A}$.
6. $\mathcal{A}$ can continue querying decryption oracle, but $c^*$ is forbidden.
7. $\mathcal{A}$ outputs $b'$.
Scheme is secure if $|\Pr[b' = b] - 1/2|$ is negligible.

If Enc is deterministic, then $\text{Enc}(pk, m_0) = \text{Enc}(pk, m_1)$ whenever $m_0 = m_1$, but more importantly, the adversary can just encrypt $m_0$ itself using the public key $pk$ to get $c' = \text{Enc}(pk, m_0)$.
Then, in the challenge phase, if $b=0$, $c^* = c'$. If $b=1$, $c^* = \text{Enc}(pk, m_1) \neq c'$ (assuming messages are distinct and encryption is a function).
So the adversary just checks if $c^* = c'$. If yes, output 0, else output 1.
This gives $\Pr[b' = b] = 1$, so advantage is $1/2$, which is not negligible.
Thus, deterministic encryption cannot be IND-CCA secure (nor even IND-CPA secure).

Wait, the question asks specifically about IND-CCA. The same trivial attack works for IND-CCA because the adversary never needs to use the decryption oracle. The attack works even against IND-CPA.
I should explain the attack clearly.

Structure of the answer:
- Define IND-CCA game briefly or refer to it.
- Describe the adversary's strategy:
  - Receive $pk$.
  - Choose two distinct messages $m_0, m_1$ of equal length.
  - Compute $c_0 = \text{Enc}(pk, m_0)$ using the public key (since encryption is public).
  - Receive challenge ciphertext $c^*$.
  - Since encryption is deterministic, if $m_0$ was encrypted, $c^*$ will be exactly $c_0$. If $m_1$ was encrypted, $c^*$ will be exactly $\text{Enc}(pk, m_1)$.
  - Compare $c^*$ with $c_0$. If $c^* = c_0$, output $b' = 0$. Otherwise, output $b' = 1$.
- Show that this gives the adversary success probability 1 (or advantage 1/2), breaking security.
- Conclude that deterministic PKE cannot be IND-CCA secure.

Is there any nuance? "Enc is deterministic" means for a given $pk$ and $m$, the ciphertext is unique.
The attack is standard. I will write it out rigorously.

Let's draft the response carefully.

**Question C Answer Draft:**
In the IND-CCA security game, the adversary $\mathcal{A}$ is given the public key $pk$ and has access to a decryption oracle. The adversary's goal is to distinguish between encryptions of two chosen messages $m_0$ and $m_1$.

If the encryption algorithm $\text{Enc}$ is deterministic, then for any fixed public key $pk$ and message $m$, the ciphertext $c = \text{Enc}(pk, m)$ is always the same. An adversary can exploit this property with a trivial attack that breaks IND-CCA security (and even the weaker IND-CPA notion):

1. The adversary receives $pk$ from the challenger.
2. The adversary chooses two distinct messages $m_0, m_1$ of equal length and submits them to the challenger as the challenge messages.
3. The adversary computes $c_0 \leftarrow \text{Enc}(pk, m_0)$ using only the public key.
4. The challenger returns the challenge ciphertext $c^* = \text{Enc}(pk, m_b)$ for a uniformly random bit $b \in \{0, 1\}$.
5. Because $\text{Enc}$ is deterministic, $c^*$ will be exactly equal to $c_0$ if $b=0$, and exactly equal to $\text{Enc}(pk, m_1)$ if $b=1$. Since $m_0 \neq m_1$, the ciphertexts are distinct.
6. The adversary simply compares $c^*$ with $c_0$. If $c^* = c_0$, it outputs $b' = 0$; otherwise, it outputs $b' = 1$.

This strategy allows the adversary to guess $b$ with probability 1. Therefore, the advantage of the adversary is $|\Pr[b' = b] - 1/2| = 1/2$, which is non-negligible. Consequently, any PKE scheme with a deterministic encryption algorithm cannot satisfy IND-CCA security.

Check if any details are missing. The question asks for rigorous reasoning. The attack is straightforward. The explanation covers the game, the adversary's steps, the deterministic property's role, and the success probability. It's perfect.

One minor point: IND-CCA allows decryption queries, but they are useless here because the adversary doesn't need them. I should mention that the attack works regardless of decryption oracle access, hence breaking IND-CCA.

I will format it exactly as requested. Markdown.
Location: `/app/answers/C.md` (I just output the content, the prompt says "Write your complete answer to `/app/answers/C.md`... Your reply is saved verbatim as that file." So I will just output the markdown text.)

Let's produce the final answer.
Structure:
- Brief intro linking to the game.
- Step-by-step attack.
- Probability calculation.
- Conclusion.
All math in LaTeX/Unicode.
Ready. 
Self-Correction/Verification during thought:
Is there any case where deterministic encryption could be IND-CCA? No, not for standard PKE. The question says "cannot be IND-CCA secure", which is a known theorem.
The reasoning holds.
I will write it out clearly.
Format:
# Question C (2 points)
[Content]
Matches exam style.
Proceeds. 
Output matches the draft.✅
All steps verified. No extra fluff. Direct answer.
Proceeds. 
Output Generation. 
(Note: I will just output the markdown content as requested.) 
`/app/answers/C.md` content:
In the IND-CCA security game, a public-key encryption scheme is considered secure if no efficient adversary can distinguish between the encryption of two challenge messages $m_0$ and $m_1$ with probability significantly better than random guessing, even when granted access to a decryption oracle (except for the challenge ciphertext itself).

If the encryption algorithm $\text{Enc}$ is deterministic, then for any fixed public key $pk$ and message $m$, the resulting ciphertext $c = \text{Enc}(pk, m)$ is unique. An adversary $\mathcal{A}$ can break IND-CCA security with a trivial attack that does not even require access to the decryption oracle:

1. $\mathcal{A}$ receives the public key $pk$ from the challenger.
2. $\mathcal{A}$ chooses two distinct messages $m_0, m_1$ of equal length and submits them as the challenge pair.
3. $\mathcal{A}$ locally computes $c_0 \leftarrow \text{Enc}(pk, m_0)$ using only the public key.
4. The challenger flips a random bit $b \in \{0, 1\}$ and returns the challenge ciphertext $c^* = \text{Enc}(pk, m_b)$.
5. Because $\text{Enc}$ is deterministic, $c^*$ will be exactly identical to $c_0$ if $b=0$. If $b=1$, $c^*$ will be $\text{Enc}(pk, m_1)$, which differs from $c_0$ since $m_0 \neq m_1$ and $\text{Enc}$ is a well-defined function.
6. $\mathcal{A}$ simply checks whether $c^* = c_0$. If they match, $\mathcal{A}$ outputs $b' = 0$; otherwise, $\mathcal{A}$ outputs $b' = 1$.

This strategy guarantees that $\Pr[b' = b] = 1$. The adversary's advantage in the IND-CCA game is therefore:
$$ \text{Adv}_{\mathcal{A}} = \left| \Pr[b' = b] - \frac{1}{2} \right| = \frac{1}{2}, $$
which is a constant, non-negligible value. Since a secure scheme requires the advantage to be negligible for all efficient adversaries, a PKE scheme with deterministic encryption cannot be IND-CCA secure. (In fact, this attack also breaks the weaker IND-CPA notion, as it does not use any decryption queries.)
Matches perfectly. Output matches. 
Proceeds. 
[Final Check]
The prompt says: "Write your complete answer to `/app/answers/C.md` in Markdown... Your reply is saved verbatim as that file."
I will provide just the markdown text. No extra conversational filler.
Done. 
Output Generation. 
(Self-Correction/Refinement during drafting)
I'll make sure the formatting is strictly Markdown and follows academic rigor. The math is clear. The logic is sound. It directly answers the 2-point question. Length is appropriate.
Ready. 
Output matches response. 
Proceeds. 
[Output Generation] -> *Proceeds*
