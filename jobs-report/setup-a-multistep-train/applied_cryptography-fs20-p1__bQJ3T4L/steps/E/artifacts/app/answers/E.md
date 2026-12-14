**File:** `/app/answers/E.md`  

---  

# Problem 1 – E  
### Security notion for nonce‑based MAC schemes  

Let a nonce‑based MAC be \(\Pi_{\text{NMAC}}=(\text{KGen},\text{Tag},\text{Vfy})\) with key space \(\mathcal{K}\), message space \(\mathcal{M}\), nonce space \(\mathcal{N}\) and tag space \(\mathcal{T}\).

The standard security requirement is **strong unforgeability under a nonce‑restricted chosen‑message attack** (SUF‑CMA\(^\text{N}\)).  
The game is played between a challenger \(\mathcal{C}\) and a probabilistic polynomial‑time adversary \(\mathcal{A}\).

---

## SUF‑CMA\(^\text{N}\) experiment  

```
1. K ← KGen(1^λ)
2. 𝓛 ← ∅   // list of (N,M,T) already issued
3. A receives oracle Tag_K(·,·) defined as:
       On input (N,M) :
           • if ∃ (N',M',·) ∈ 𝓛 with N'=N then abort (nonce reuse)
           • T ← Tag(K,N,M)
           • store (N,M,T) in 𝓛
           • return T
4. A outputs a triple (N*,M*,T*)
5. A wins iff
       (i) Vfy(K,N*,M*,T*) = 1, and
       (ii) (N*,M*,T*) ∉ 𝓛               // the tag is *new* 
```

The **advantage** of \(\mathcal{A}\) is  

\[
\operatorname{Adv}^{\text{SUF-CMA}^\text{N}}_{\Pi_{\text{NMAC}}}(\mathcal{A})
   \;=\;
   \Pr\big[\,\text{Exp}^{\text{SUF-CMA}^\text{N}}_{\Pi_{\text{NMAC}}}(\mathcal{A})=1\,\big].
\]

A scheme \(\Pi_{\text{NMAC}}\) is **strongly unforgeable** if for every PPT adversary \(\mathcal{A}\) the advantage is negligible in the security parameter \(\lambda\).

---

## Intuition  

*The adversary may request tags on any messages of its choice, but it must supply a *fresh* nonce for each query.*  
A successful forgery may be either:

1. a **new message** (or a new nonce) for which the adversary never received a tag, or  
2. a **re‑use of a previously queried message** together with a *different* tag (hence “strong” unforgeability).  

Because nonces are required to be unique, the adversary cannot simply replay a previously obtained tag with the same nonce; it must produce a tag that was never returned by the Tag oracle.  

If no PPT adversary can achieve non‑negligible advantage, we say that the nonce‑based MAC satisfies the desired security notion. ∎
