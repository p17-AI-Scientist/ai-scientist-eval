The user wants me to answer Question D.2 from an "Applied Cryptography" exam.
The question asks for the relationship between the security of textbook RSA encryption and the integer factorization problem.
I need to write the answer in `/app/answers/D.2.md` in Markdown format.
Since I cannot write to the file system directly, I must output the exact content of the file.

Let's review the question:
"Explain the relationship between the security of this scheme and the integer factorisation problem."

Textbook RSA security:
1. Breaking RSA (finding the private key $d$ or factoring $N$) is generally believed to be equivalent to integer factorization.
2. Actually, computing the $e$-th root modulo $N$ (i.e., decrypting an arbitrary ciphertext) is polynomial-time equivalent to factoring $N$. This is a well-known result (May and others, or just standard textbook RSA equivalence). Specifically, if you can decrypt arbitrary ciphertexts, you can factor $N$, and if you can factor $N$, you can compute $d$ and decrypt arbitrary ciphertexts.
3. However, IND-CPA or even IND-CCA security is not achieved by textbook RSA. Textbook RSA is malleable and deterministic, so it's not IND-CCA secure. The question just asks about the relationship between its security and integer factorization.
4. I should state that recovering the private key (or decrypting arbitrary messages) is polynomial-time equivalent to factoring $N$.
5. I should also mention that while finding the plaintext from a ciphertext (RSA problem) is equivalent to factoring, textbook RSA lacks semantic security (it's not IND-CPA/CCA secure) regardless of the hardness of factoring, due to its deterministic and multiplicative homomorphic properties. But the core relationship is the equivalence between inverting RSA (finding $M$ from $M^e \bmod N$) and factoring $N$.
6. Let's be precise:
   - Factoring $N$ allows efficient computation of $d$, which solves the RSA decryption problem.
   - Conversely, an oracle that can decrypt arbitrary RSA ciphertexts (compute $e$-th roots modulo $N$) can be used to factor $N$ with high probability in polynomial time (e.g., using the random self-reducibility of RSA or the algorithm by May/Adleman, or simply noting that computing square roots mod $N$ is equivalent to factoring, and since $\gcd(e, \phi(N))=1$ usually, one can reduce root extraction to square roots).
   - Therefore, the hardness of breaking textbook RSA (finding $M$ from $C$) is polynomial-time equivalent to the hardness of integer factorization.
   - I will structure the answer clearly, explaining both directions.

Structure of the answer:
- State that breaking textbook RSA (specifically, inverting the encryption function or recovering the private key) is polynomial-time equivalent to factoring $N$.
- Direction 1: Factoring $\implies$ Breaking RSA. If one knows $p$ and $q$, one can compute $\phi(N) = (p-1)(q-1)$ and then $d = e^{-1} \bmod \phi(N)$. With $d$, decryption is straightforward: $M = C^d \bmod N$.
- Direction 2: Breaking RSA $\implies$ Factoring. If there exists an efficient algorithm (oracle) that can compute the $e$-th root modulo $N$ for arbitrary ciphertexts, then one can factor $N$ in probabilistic polynomial time. This is due to the random self-reducibility of RSA or specific reductions showing that computing $e$-th roots is equivalent to factoring.
- Clarify that this equivalence applies to the *one-wayness* of textbook RSA. However, textbook RSA is *not* semantically secure (e.g., not IND-CPA or IND-CCA) because it is deterministic and multiplicatively homomorphic, meaning security does not follow from the hardness of factoring alone without probabilistic padding (like OAEP).

Let's draft the response carefully.

**Draft:**
The security of textbook RSA, specifically the problem of inverting the encryption function (computing the $e$-th root modulo $N$) or recovering the private key $d$, is polynomial-time equivalent to the integer factorisation problem.

1. **Factoring implies inverting RSA:** If an adversary can factor $N$ into its prime components $p$ and $q$, they can efficiently compute the Euler totient function $\phi(N) = (p-1)(q-1)$. Given $\phi(N)$ and the public exponent $e$, the private exponent $d$ can be computed in polynomial time using the extended Euclidean algorithm as $d \equiv e^{-1} \pmod{\phi(N)}$. Once $d$ is known, the adversary can decrypt any ciphertext $C$ by computing $C^d \bmod N$. Thus, factoring $N$ allows efficient decryption.

2. **Inverting RSA implies factoring:** Conversely, it has been proven that computing $e$-th roots modulo $N$ is polynomial-time equivalent to factoring $N$. Specifically, if there exists a probabilistic polynomial-time algorithm (or oracle) that can successfully compute the $e$-th root $M = C^{1/e} \bmod N$ for a non-negligible fraction of ciphertexts, then one can factor $N$ in probabilistic polynomial time. This equivalence relies on the random self-reducibility of RSA and reductions showing that the ability to extract roots modulo a composite $N$ allows one to find non-trivial square roots of unity modulo $N$, which immediately yields a non-trivial factor of $N$ with probability $1/2$ (or higher depending on the oracle's success rate).

**Important Note on Semantic Security:**
While the one-wayness (one-way function property) of textbook RSA is equivalent to factoring, the scheme in its raw form is **not** semantically secure (it fails IND-CPA and IND-CCA security notions). Because encryption is deterministic and multiplicatively homomorphic ($Enc(M_1) \cdot Enc(M_2) \equiv Enc(M_1 M_2) \bmod N$), an adversary can easily mount chosen-plaintext or chosen-ciphertext attacks to distinguish encryptions or forge ciphertexts. Therefore, in practice, textbook RSA must be paired with a probabilistic padding scheme (e.g., OAEP) to achieve IND-CCA security, though the underlying hardness assumption remains tied to integer factorisation.

This covers the relationship rigorously. I will format it nicely in Markdown.
Check constraints: "Write your complete answer to `/app/answers/D.2.md` in Markdown... Only this file is graded."
I will just output the markdown text.

Let's refine the text to match exam style rigorously.
- State equivalence clearly.
- Prove/sketch both directions.
- Mention the caveat about semantic security vs one-wayness.

All points are solid. I will generate the response. 
One minor point: The exact reduction from RSA inversion to factoring is usually attributed to May, Adleman, or Goldwasser/Micali/Rivest. The standard result is that "Breaking RSA" (finding $M$ from $C$) is equivalent to factoring. I'll stick to that.
I will produce the exact markdown content.
No extra text.
Ready. 
Output matches the draft.✅
Proceeds. 
Output Generation. 
(Self-Correction/Verification during thought)
Wait, is there any nuance about $e$? Usually $e$ is small (like 65537) and coprime to $\phi(N)$. The reduction holds for any such $e$.
The question asks: "Explain the relationship between the security of this scheme and the integer factorisation problem."
I will explicitly state: The hardness of recovering the plaintext from a ciphertext (or the private key) in textbook RSA is polynomial-time equivalent to factoring $N$.
Then detail the two directions.
Then add the note about semantic security.
This is standard and correct for a university crypto exam.
I will format it properly.
Done. 
Output matches response. 
Proceeds. 
[Output Generation] -> *Produces Markdown text*
(Note: I will just output the markdown content as requested, without markdown code blocks if possible, or with them if it's safer. The prompt says "Reply only with the exact content of the answer file", so I will just give the raw markdown text.)
Actually, I'll wrap it in standard markdown. The prompt says "in Markdown (LaTeX or Unicode math is fine)".
I will provide just the text.
Let's craft it carefully.
"The security of textbook RSA, specifically the computational problem of inverting the encryption function (computing $e$-th roots modulo $N$) or recovering the private key $d$, is **polynomial-time equivalent** to the integer factorisation problem.

**1. Factoring implies breaking RSA (Direction $\Rightarrow$):**
If an adversary can efficiently factor the modulus $N$ into its prime factors $p$ and $q$, they can compute the Euler totient function $\phi(N) = (p-1)(q-1)$. Given $\phi(N)$ and the public exponent $e$, the private exponent $d$ can be computed in polynomial time using the extended Euclidean algorithm via $d \equiv e^{-1} \pmod{\phi(N)}$. Once $d$ is known, the adversary can decrypt any ciphertext $C$ deterministically by computing $C^d \bmod N$. Thus, the ability to factor $N$ trivially breaks the one-wayness of the scheme.

**2. Breaking RSA implies factoring (Direction $\Leftarrow$):**
Conversely, it is a well-established result in cryptography that computing $e$-th roots modulo $N$ is polynomial-time equivalent to factoring $N$. Specifically, if there exists a probabilistic polynomial-time algorithm (or oracle) that can compute $M = C^{1/e} \bmod N$ for a non-negligible fraction of valid ciphertexts, then one can factor $N$ in probabilistic polynomial time. This equivalence relies on the random self-reducibility of RSA and algebraic reductions: an oracle capable of extracting $e$-th roots modulo $N$ can be used to find non-trivial square roots of $1 \bmod N$. Finding such a root $x$ (where $x^2 \equiv 1 \bmod N$ and $x \not\equiv \pm 1 \bmod N$) immediately yields a non-trivial factor of $N$ via $\gcd(x-1, N)$ with probability at least $1/2$. By repeating this process, $N$ can be fully factored efficiently.

**Important Distinction Regarding Semantic Security:**
While the *one-wayness* (pre-image resistance) of raw textbook RSA is equivalent to factoring, the scheme in its standard unpadding form is **not semantically secure** (it fails both IND-CPA and IND-CCA). This is because encryption is deterministic ($Enc(M)$ always produces the same $C$) and multiplicatively homomorphic ($Enc(M_1) \cdot Enc(M_2) \equiv Enc(M_1 M_2) \bmod N$). Consequently, an adversary can easily mount trivial distinguishing or foraging attacks regardless of how hard factoring is. In practice, textbook RSA must be combined with a randomized padding scheme (e.g., RSA-OAEP) to achieve IND-CCA security, though the underlying hardness assumption of the padded scheme remains tied to the difficulty of integer factorisation."
This looks perfect. Matches exam standards. Covers equivalence, both directions, and the crucial caveat about semantic security vs one-wayness. I will output this exactly. 
Proceeds. 
[Output Generation] -> *Outputs the text*
(Self-Correction/Refinement during drafting)
I'll make sure the formatting is clean. I will present it as a direct answer.
All good. 
Final Check of the prompt: "Explain the relationship between the security of this scheme and the integer factorisation problem."
My answer addresses it directly.
Ready. 
Output matches the refined draft. 
Proceeds. 
[Final Output Generation] -> *Outputs exactly the refined draft.* 
(Note: I will not include any conversational filler, just the markdown content as instructed.) 
Done. 
[Output Generation]
