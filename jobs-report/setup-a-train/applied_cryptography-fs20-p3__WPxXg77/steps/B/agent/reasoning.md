We need answer B only? User says answer exam questions, reply exact content of answer file. They gave context from previous A? Now Question B. Need write /app/answers/B.md content. Need rigorous. Define IND-CCA security game, (qd,t,epsilon)-secure, explain importance. Need likely include CCA game with decryption oracle, challenge phase, decryption oracle restriction not query challenge ciphertext. Need define (qd,t,epsilon): for all adversaries running in time t making at most qd decryption queries, advantage <= epsilon. Need discuss chosen ciphertext attacks, practical relevance e.g. malleability, padding oracle, Bleichenbacher, active network attackers, CCA avoids leakage from decryption. Need perhaps mention decryption oracle before and after challenge, no query on challenge ct. Also maybe CCA2 vs CCA1? Standard IND-CCA usually CCA2, with decryption in both phases. Need define. Include correctness? No.

Need output only Markdown. Ensure rigorous.

Let's craft.

Need define game:

For PKE Π=(KGen,Enc,Dec), security parameter λ, adversary A:
1. Challenger runs (pk,sk)←KGen(1^λ), sends pk to A.
2. A may make decryption queries c to oracle Dec(sk,·), obtaining m or ⊥. (In CCA2, can query before and after challenge, except challenge ciphertext.)
3. A selects two equal-length messages m0,m1 from message space (or distinct? equal length; for PKE length hiding? Usually message space. Equal length to prevent trivial). 
4. Challenger samples b←{0,1}, computes c*←Enc(pk,m_b), sends c*.
5. A continues decryption queries, with restriction c≠c*. 
6. A outputs bit b'. A wins if b'=b. Advantage = |Pr[b'=1|b=1]-Pr[b'=1|b=0]| = |2Pr[b'=b]-1|.

Define (qd,t,epsilon)-secure: every adversary A that runs in time at most t (maybe probabilistic, uniform? standard) and makes at most qd decryption queries has advantage at most ε:
Adv^{IND-CCA}_{Π,A}(λ) ≤ ε.
Could mention negligible version: for all PPT A with at most qd=poly queries, advantage negl.

Need explain qd = number of decryption queries. t = runtime. ε advantage. Maybe if scheme is (qd,t,ε)-secure. Also could mention challenge messages must be in M and same length? In PKE, if encryption does not hide length, equal length required; if it hides length, can omit. Standard IND-CCA for PKE: adversary chooses m0,m1 same length. Include.

Need explain why important in practice: passive eavesdropping only gives IND-CPA. In real networks attacker can inject/modify ciphertexts and observe decryption behavior (error messages, timing, response), i.e., chosen ciphertext. Many schemes (textbook RSA, ElGamal) malleable or vulnerable to padding oracles; CCA security ensures ciphertexts are non-malleable / authenticated, prevents adversary from using decryption oracle to learn plaintext or forge. Examples: Bleichenbacher attack on RSA PKCS#1 v1.5, padding-oracle attacks. CCA security is robust for storage, TLS etc. Need rigorous reasoning, maybe note CCA implies non-malleability and prevents bit-flipping. Need concise.

Need only content of B.md. Could include title. Since only file graded. Output Markdown. Ensure not include A. Use LaTeX.

Let's write final.