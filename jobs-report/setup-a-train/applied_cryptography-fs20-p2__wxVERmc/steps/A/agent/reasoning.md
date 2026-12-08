We need answer question. Need write complete answer to file, but as ChatGPT reply only content. We cannot tools. Need craft rigorous exam answer defining IND-CPA and INT-CTXT for AE, advantages, resources/security. Need maybe include diagrams in text. Need be careful: AE scheme Π=(K,E,D) or (Gen,Enc,Dec), possibly encryption deterministic? AE with nonce? Context generic composition. We need definitions standard. Question A asks security for AE in terms of two notions. Need define IND-CPA and INT-CTXT. Advantage. "state what it means for AE scheme to be secure in terms of resources consumed by adversary." Could state (t,q,μ)-secure if advantage ≤ negligible etc. Need include diagrams maybe pseudocode games.

Need answer exact content of A.md. The exam likely expects definitions. Let's reason.

AE scheme with key generation, encryption Enc_K: M -> C maybe randomized/stateful; decryption Dec_K: C -> M ∪ {⊥}. For AEAD with AD maybe not needed. We can ignore associated data or mention no AD. IND-CPA game:

Game IND-CPA_Π^A:
- K ← Gen (or K←$K)
- b←${0,1}
- A^Enc_K(·) can query encryption oracle; adversary submits m0,m1 equal length? In private-key encryption, challenge oracle is LR encryption: on query (m0,m1), returns Enc_K(m_b). Since AE encryption may be randomized or nonce-based, LR oracle must handle randomness/nonces consistently. For standard IND-CPA for symmetric encryption: adversary has access to encryption oracle E_K(·); chooses m0,m1 same length; receives E_K(m_b); can continue query E_K. Advantage Adv^ind-cpa = |Pr[Expt=1] - 1/2|. Some define two experiments. For nonce-based AE, encryption oracle Enc_K(nonce?, message) but with challenge pair; nonce should be unique. Could simplify.

INT-CTXT game:
- K←Gen
- A has access to encryption oracle Enc_K and perhaps decryption? Standard INT-CTXT: A given encryption oracle and maybe decryption oracle? Let's recall definitions. Bellare-Namprempre: INT-CTXT: adversary has access to encryption oracle E_K and decryption oracle D_K; wins if it outputs (C or ciphertext) not previously obtained from encryption oracle, and D_K(C) ≠ ⊥. Advantage Pr[forgery]. Many formulations allow decryption oracle? In AE security usually INT-CTXT with encryption oracle only? Let's distinguish.

Standard INT-CTXT (ciphertext integrity): adversary is given access to encryption oracle E_K(·). It wins if it outputs a ciphertext c such that D_K(c) ≠ ⊥ and c was not output by E_K during the game. Advantage = Pr[win]. Some definitions provide decryption oracle too (INT-CTXT is "unforgeability of ciphertexts" with encryption oracle and decryption oracle? Actually CTXT: adversary has encryption and decryption oracles; wins if it produces a new valid ciphertext. If decryption oracle available, still can't submit previous ciphertexts? Let's check.)

From Katz-Lindell? Authenticated encryption: CCA? They define unforgeable ciphertext: adversary given oracle Enc_k, succeeds if outputs c not previously returned by Enc and Dec_k(c) ≠ invalid. No decryption oracle. Then "authenticated encryption" = IND-CPA + INT-CTXT, equivalent to IND-CCA3? Hmm.

Bellare-Rogaway? Let's search memory: INT-CTXT game: adversary has access to E_K(·) and D_K(·). It wins if it asks D_K a ciphertext C that was never the output of E_K and D_K(C) ≠ ⊥. The advantage is probability. This is with decryption oracle. But if decryption oracle is available, it can decrypt arbitrary ciphertexts except target? Wait it can query all; if any valid new ciphertext found. Encryption oracle alone enough? With decryption oracle, it can get valid ciphertexts? It can just choose from encryption oracle outputs (excluded). It can query decryption to learn validity. This is stronger. But in AE, decryption oracle is not typically in AE security? Actually AE security in Bellare-Namprempre is IND-CPA + INT-CTXT. INT-CTXT may include decryption oracle. Need mention convention.

Let's recall exact definition from Bellare-Namprempre "Authenticated Encryption: Relations among notions and analysis of the generic composition paradigm" (2000). They define:
- IND-CPA: adversary has oracle E_K(·); picks m0,m1; gets E_K(mb); etc.
- INT-CTXT: adversary given E_K and D_K oracles; wins if it can produce a ciphertext not previously obtained from E_K that decrypts under D_K to non-⊥. Adv^{int-ctxt}_Π(A) = Pr[Expt=1]. Expt:
   K←K; S←∅; run A^E_K,D_K; when A calls E(m), add ciphertext to S; when A calls D(c), if c∉S and D(c)≠⊥ return 1.
So decryption oracle included. But some define "INT-CTXT" with only encryption; with decryption it's sometimes "INT-CTXT" too.

Need answer can state convention: A is given encryption oracle, and in stronger standard formulation also decryption oracle; including decryption only makes definition stronger. But exam likely expects specific. Need be precise.

Question: "Security for AE schemes is defined in terms of combination of two security notions: indistinguishability under chosen plaintext attacks (IND-CPA security) and integrity of ciphertexts (INT-CTXT security). Give definitions..." Since standard AE uses IND-CPA + INT-CTXT, and INT-CTXT usually defined with encryption oracle only? Let's decide.

Let's look in memory from university courses: Authenticated Encryption definition: AE secure if (IND-CPA, INT-CTXT). They may define:
- IND-CPA: For all PPT A, Adv = |Pr[Exp^{ind-cpa-1}=1]-Pr[Exp^{ind-cpa-0}=1]| negligible where oracle is Enc.
- INT-CTXT: Experiment: K←K; run A^{Enc_K}; A outputs c; if Dec_K(c)≠⊥ and c not equal to any output of Enc_K then 1. Adv = Pr[...]. They often don't include decryption oracle because AE's decryption oracle is not part of chosen ciphertext? Wait in AE, an adversary can always submit ciphertexts to receiver? In real, decryption oracle maybe allowed in CCA? But they combine IND-CPA + INT-CTXT to achieve IND-CCA. If INT-CTXT includes decryption oracle, then AE secure implies IND-CCA? Let's recall theorem: IND-CPA ∧ INT-CTXT ⇒ IND-CCA. In proof, decryption queries in CCA are answered using decryption oracle; if valid and not challenge then INT-CTXT would be violated. This uses INT-CTXT with decryption oracle. So likely INT-CTXT does include decryption oracle. Wait if AE scheme is IND-CPA+INT-CTXT (with decryption oracle), then immediate IND-CCA. The theorem is known. But if INT-CTXT only encryption oracle, then to simulate decryption queries, one can return ⊥ for invalid; to know validity? Actually indistinguishability cannot detect invalid? Hmm. For CCA proof, decryption oracle in CCA returns Dec(c) possibly valid. Need INT-CTXT to ensure adversary cannot ask a valid new ciphertext; if it does, abort. Without decryption oracle in INT-CTXT, still can identify forgery from final output only. But in CCA, decryption query itself is a forgery attempt. Need INT-CTXT with decryption oracle to catch. So standard INT-CTXT includes decryption oracle indeed.

However many basic definitions of "ciphertext integrity" exclude decryption oracle because it's about integrity not privacy; but encryption oracle enough? Let's verify: Bellare-Namprempre define INT-CTXT with both E and D oracles. Yes.

Question says "indistinguishability under chosen plaintext attacks (IND-CPA security) and integrity of ciphertexts (INT-CTXT security)." They don't mention CCA. Need define.

Need "state what it means for an AE scheme to be secure in terms of resources consumed by the adversary." Means formal asymptotic: for all probabilistic polynomial-time adversaries, advantage negligible; or concrete: (t,q_e,q_d,μ)-secure if any adversary running time at most t, making at most q_e encryption queries totaling μ bits and q_d decryption queries has advantage at most ε. AE secure if both advantages negligible as function of security parameter. Since points 4, concise.

Need include resources: running time t, number of encryption queries q_e, total plaintext/ciphertext length μ, number of decryption queries q_d. For IND-CPA: t, q, μ; no decryption. For INT-CTXT: t, q_e, μ, q_d (if decryption oracle). If no decryption oracle omit q_d. State advantage functions.

Need be careful about nonce-based AE: encryption may take nonce. Question generic composition likely uses schemes with encryption oracle. Could mention if scheme uses nonce/IV, oracle enforces uniqueness (or returns per nonce). But not necessary.

Let's craft final answer in Markdown. Need "exact content of answer file" only. So final is markdown. No framing? The final answer should be content. Need not include "Here is". Just markdown.

Let's write rigorous with notation. Include games in pseudocode blocks as diagrams. Define scheme. Use left-or-right or real-or-random? Give both maybe. Need avoid ambiguity.

Let's craft:

Let Π=(Gen,Enc,Dec) be symmetric AE scheme, key space K, message space M, ciphertext space C. For randomized Enc, randomness sampled internally; for nonce-based, oracle assigns fresh nonce (or adversary specifies unique nonce). Dec_K deterministic with outputs m∈M or ⊥.

IND-CPA:

Game IND-CPA^b_Π(A), b∈{0,1}:
K←Gen(1^k); b'←A^{LR_K(·,·)}(1^k)
LR_K(m0,m1): require |m0|=|m1| (and nonce uniqueness if nonce-based); return Enc_K(m_b).
A may make multiple LR queries. At end output b'. Advantage:
Adv_Π^{ind-cpa}(A)=|Pr[IND-CPA^1=1]-Pr[IND-CPA^0=1]| = |Pr[b'=b]-1/2| maybe not exactly: Pr[b'=b]= (Pr[b'=1|b=1]+Pr[b'=0|b=0])/2, so 2Pr? Let's compute. If Adv = |Pr[Exp1=1]-Pr[Exp0=1]|. If A's success probability Succ = Pr[b'=b] = (1/2)(Pr[b'=1|b=1]+Pr[b'=0|b=0]) = (1/2)(P1 + (1-P0)) = 1/2 + (P1-P0)/2. Thus |Pr[b'=b]-1/2| = (1/2)|P1-P0|. So careful. Standard Adv = |Pr[b'=b]-1/2| or |Pr[Exp1=1]-Pr[Exp0=1]|. Need consistent. Use Adv = |Pr[IND-CPA^1=1]-Pr[IND-CPA^0=1]|. Then if mention guessing success: = 2|Pr[b'=b]-1/2|. Or define advantage as |Pr[b'=b]-1/2|. The question "define adversary’s advantage" no fixed; use standard. Maybe define as 2Pr[win]-1. Let's choose one and be clear.

I'll define Adv = |Pr[Exp^1=1] - Pr[Exp^0=1]|. Maybe also note equivalent to 2|Pr[b'=b]-1/2|. For INT-CTXT advantage = Pr[Expt=1].

INT-CTXT game:
K←Gen(1^k); S←∅; run A^{Enc_K(·), Dec_K(·)}(1^k). For encryption query m, compute c←Enc_K(m), S←S∪{c}, return c. For decryption query c, return Dec_K(c). A outputs c* (or the game sets win if any decryption query c ∉ S with Dec_K(c)≠⊥). Win if c* ∉ S and Dec_K(c*)≠⊥. (If win on any decryption query, same probability for final output by standard). Advantage Adv_Π^{int-ctxt}(A)=Pr[Win]. If using only encryption oracle, omit Dec oracle and win condition same. But standard with D included. Need avoid confusion: If game wins immediately on decryption query, then A can't continue; define. We can present both. Maybe say "The standard definition I use gives A both oracles; some texts omit the decryption oracle, which only weakens the notion." This is robust.

Need define secure: For every PPT A, Adv negligible. Concrete: Π is (t,q_e,q_d,μ,ε)-IND-CPA secure if every A with runtime ≤t and encryption queries ≤q_e totaling ≤μ has Adv ≤ε. Similarly INT-CTXT with q_e, q_d, μ, etc. AE is (t,q_e,q_d,μ,ε)-secure if both advantages ≤ε (or negligible). Need mention probability over coins of Gen, Enc, A. For INT-CTXT, q_d decryption queries. If no decryption oracle set q_d=0.

Need maybe mention "AE scheme secure if both IND-CPA and INT-CTXT secure, with advantages negligible in k." Resources consumed: time, number and total length of oracle queries, decryption queries, number of challenge queries, etc. For asymptotic: PPT.

Need maybe include "integrity of ciphertexts" means no adversary can produce a new valid ciphertext that decrypts without ⊥ except with negligible probability, even after seeing encryptions and decryptions. Need mention ciphertext unique? For randomized AE, multiple ciphertexts for same plaintext; S tracks exact ciphertexts returned. If nonce-based and deterministic, c previously output excluded.

Need maybe include diagram via pseudocode. Good.

Need answer only content.

Let's ensure rigorous. Use \mathsf or Markdown. The final should be complete answer. Could be:

```
Let Π=(Gen,Enc,Dec) ...
```

Need "in terms of resources consumed by adversary" maybe include concrete security statement:
"An AE scheme is secure if for every PPT A the advantages are negligible. More concretely, for a security parameter k and a resource bound R=(t,q_e,q_d,μ), it is (R,ε)-secure if for all A with time(A)≤t, #Enc≤q_e, total plaintext length≤μ, #Dec≤q_d, Adv^ind-cpa(A)≤ε and Adv^int-ctxt(A)≤ε. Often ε=negl(k); if only one advantage has a resource, understand the others as bounded accordingly."

Need perhaps specify "indistinguishability under chosen plaintext attacks" in private-key setting: A can query encryption oracle for plaintexts of its choice, but not decryption. Challenge: A chooses two equal-length messages and receives encryption of one; can continue encrypting. "Multiple challenge queries with left-or-right" is standard. We can also present single challenge for simplicity. Since exam maybe expects single challenge. But give left-or-right is fine. Need not overcomplicate.

Potential issue: For AE schemes, encryption may be randomized, so left-or-right oracle should encrypt selected message with fresh randomness, and nonce uniqueness if nonce-based. If adversary can query same nonce? In nonce-based AE, nonce must not repeat; oracle should handle. Could say "For nonce-based AE, the oracle enforces the usual nonce uniqueness, or the adversary supplies distinct nonces." Good.

Potential issue: INT-CTXT with decryption oracle: If A can query decryption oracle on ciphertexts not in S, and win if valid, then if it ever gets a valid new ciphertext it wins. Then what is final output? Standard game: A has E and D oracles, but win if it produces a ciphertext C not in S with D(C)≠⊥. It is often modeled as "the experiment returns 1 if A ever submits a valid new ciphertext to D; otherwise A outputs a ciphertext." To simplify, we can define an oracle D that, upon any query c∉S with Dec(c)≠⊥, sets win flag. This avoids final output. But standard: run A; for each decryption query c, if c∉S and Dec(c)≠⊥ set win; at end if win=1. This is equivalent to A eventually outputs such c. We'll write.

Let's consider if decryption oracle should include challenge ciphertexts? S is set of encryption outputs; if decryption query c in S, return Dec(c) normally (could be m). If c not in S and valid, win. If c not in S and invalid, return ⊥ and continue. If c in S, not win. Good.

Need maybe mention "A must not submit a ciphertext previously returned by Enc to D as forgery; those are legitimate."

Need maybe mention "For deterministic encryption with unique ciphertext per message, S can be messages? But use ciphertext set."

Need "state what it means for an AE scheme to be secure in terms of resources consumed by adversary." Could mention "Advantage is a function of k; security means no feasible adversary with these resources has non-negligible advantage." Good.

Let's craft final with sections.

Potential inclusion: "If one uses real-or-random IND-CPA instead of left-or-right, equivalent." Not necessary.

Need ensure final answer not too long but sufficient. Desired oververbosity 5; exam 4 points; answer moderate. We can include pseudocode games. Good.

Let's write final answer as Markdown. Use Unicode or LaTeX. Ensure no external framing. 

Let's formulate:

```
Let k be security parameter and Π=(Gen,Enc,Dec).
...
```

For IND-CPA:
```
Experiment IND-CPA^b_Π(A):
  K←Gen(1^k)
  b'←A^{LR_K(·,·)}(1^k)
  return b'
LR_K(m0,m1):
  require |m0|=|m1| (and admissible nonces)
  return Enc_K(m_b)
```
Actually LR uses b from experiment. A has oracle. At end return b'. Exp^b returns b'. Advantage = |Pr[IND-CPA^1=1]-Pr[IND-CPA^0=1]|. Since Exp returns b'? If A output b'=1, then Exp1 Pr=Pr[b'=1|b=1], Exp0 Pr=Pr[b'=1|b=0]. Advantage = difference. Correct. Alternatively if A outputs b' and experiment returns 1 if b'=b, then advantage = |2Pr[win]-1|. We can avoid ambiguity by define experiment returns b' and advantage as above. Mention equivalent.

Wait: If Exp returns b', then Exp1=1 means b'=1, Exp0=1 means b'=1. Difference = Pr[b'=1|b=1]-Pr[b'=1|b=0]. That's standard. Good.

But if A can guess b, then in Exp0, output b'=0 would be "correct" but Exp returns b'=0, not 1. So advantage formula still works. Fine.

Maybe standard left-or-right advantage is |Pr[Exp^1=1]-Pr[Exp^0=1]| with Exp returns b'. Yes.

For INT:
```
Experiment INT-CTXT_Π(A):
  K←Gen(1^k); S←∅; win←0
  run A^{Enc_K(·),Dec_K(·)}(1^k)
  Enc_K(m): c←Enc_K(m); S←S∪{c}; return c
  Dec_K(c): 
    m←Dec_K(c)
    if m≠⊥ and c∉S then win←1
    return m
  return win
```
But if A can make decryption query after win, still win=1. Fine.
If only final forgery: A outputs c*, return 1 iff Dec(c*)≠⊥ and c*∉S. Equivalent if A can query decryption; any successful decryption query can be output. Actually if A can query D, it can just output c; yes equivalent. We can mention.

Adv = Pr[Win].

Need define "S contains all ciphertexts returned by Enc; if randomized, exact strings; if nonce-based, including nonce/IV."

Security statement:
```
Π is IND-CPA-secure if for every PPT A, Adv^ind-cpa(A)=negl(k). ...
AE-secure if both.
Concrete: for resource bounds t, q_e, q_d, μ, ε, ... 
```

Need maybe mention "chosen plaintext attacks" means encryption oracle only. "INT-CTXT" means ciphertext integrity. Good.

Let's produce final.

Wait: The system says "Your reply is saved verbatim as that file." So final should be exactly the content. Good.

Let's final with no extra.