# Problem 2 – Authenticated Encryption

## Question D – Sketch proof that **Encrypt‑then‑MAC (EtM)** is generically secure (6 points)

We consider the following generic composition of an IND‑CPA symmetric‑encryption scheme
\(\Pi_E = (\mathsf{KGen}_E,\mathsf{Enc},\mathsf{Dec})\) and a SUF‑CMA MAC scheme
\(\Pi_M = (\mathsf{KGen}_M,\mathsf{Tag},\mathsf{Vfy})\).

```
KeyGen:
    k_E ← KGen_E() , k_M ← KGen_M()
    k ← (k_E , k_M)

Enc_k(m,ad):
    c ← Enc_{k_E}(ad , m)          // ciphertext (includes IV/nonce)
    t ← Tag_{k_M}(c)               // MAC on the *ciphertext*
    return (c , t)

Dec_k(c , t):
    if Vfy_{k_M}(c , t)=⊥ then return ⊥
    m ← Dec_{k_E}(c)
    return m
```
The construction is called **Encrypt‑then‑MAC** (EtM).  We prove that it yields an
**authenticated‑encryption (AE)** scheme, i.e. it is both IND‑CPA and INT‑CTXT secure,
*provided only* that:
- \(\Pi_E\) is IND‑CPA secure, and
- \(\Pi_M\) is strongly unforgeable under chosen‑message attack (SUF‑CMA).
The proof is a standard hybrid‑argument and reduction; we give a sketch suitable for an exam.

---
### 1. Confidentiality (IND‑CPA)

**Goal.** Show that any PPT adversary \(\mathcal{A}\) that wins the IND‑CPA game against the EtM construction with non‑negligible advantage can be turned into a PPT adversary \(\mathcal{B}\) that breaks the IND‑CPA security of \(\Pi_E\).

**Reduction.** \(\mathcal{B}\) receives a challenge from its IND‑CPA challenger:
- a key \(k_E\) (unknown) and two messages \(m_0,m_1\).
- It must output a bit guessing which message was encrypted.

\(\mathcal{B}\) runs \(\mathcal{A}\) and forwards all of \(\mathcal{A}\)’s encryption queries to its own challenger, *ignoring* the MAC part:
1. On a query \((m,ad)\) from \(\mathcal{A}\), \(\mathcal{B}\) forwards \(m\) (and \(ad\) if the underlying encryption is AD‑aware) to its IND‑CPA challenger and receives a ciphertext \(c\).
2. \(\mathcal{B}\) then computes a fresh MAC tag \(t \gets \mathsf{Tag}_{k_M}(c)\) using a MAC key \(k_M\) that it generated itself (via \(\mathsf{KGen}_M\)).
3. It returns \((c,t)\) to \(\mathcal{A}\).

Because the MAC key is independent of the encryption key, the tag is a *random* value from \(\mathcal{A}\)’s view; it reveals no information about the underlying plaintext beyond what is already in \(c\).  Hence the view of \(\mathcal{A}\) in this hybrid is *identical* to its view in the real EtM game, except that the encryption oracle is the IND‑CPA challenger’s oracle.  Consequently, \(\mathcal{A}\)’s advantage in distinguishing \(m_0\) from \(m_1\) translates directly to \(\mathcal{B}\)’s advantage in the underlying IND‑CPA game.

Formally,
\[
\operatorname{Adv}^{\mathrm{ind	ext{-}cpa}}_{\mathcal{A}}(\lambda)
\le \operatorname{Adv}^{\mathrm{ind	ext{-}cpa}}_{\mathcal{B}}(\lambda).
\]
Since \(\Pi_E\) is IND‑CPA secure, the RHS is negligible, and therefore \(\mathcal{A}\)’s advantage must be negligible.  Hence EtM is IND‑CPA secure.

---
### 2. Integrity (INT‑CTXT)

**Goal.** Show that any PPT adversary \(\mathcal{F}\) that forges a ciphertext/tag pair for the EtM scheme can be transformed into a PPT adversary \(\mathcal{G}\) that forges a MAC tag for \(\Pi_M\), violating SUF‑CMA.

**Reduction.** \(\mathcal{G}\) participates in a SUF‑CMA game with its MAC challenger, receiving a MAC key \(k_M\) (unknown) and access to a tagging oracle \(\mathsf{Tag}_{k_M}(\cdot)\).  \(\mathcal{G}\) also generates its own encryption key \(k_E \gets \mathsf{KGen}_E()\).  It now runs \(\mathcal{F}\) as follows:
1. Whenever \(\mathcal{F}\) asks for an encryption of a message \(m\) (with optional associated data \(ad\)), \(\mathcal{G}\) computes \(c \gets \mathsf{Enc}_{k_E}(ad,m)\).
2. To obtain the corresponding tag, \(\mathcal{G}\) queries its MAC tagging oracle on the *ciphertext* \(c\): \(t \gets \mathsf{Tag}_{k_M}(c)\).
3. It returns the pair \((c,t)\) to \(\mathcal{F}\).

When \(\mathcal{F}\) finally outputs a purported forgery \((c^{\dagger}, t^{\dagger})\), \(\mathcal{G}\) checks whether \(c^{\dagger}\) was ever supplied to \(\mathcal{F}\).  By the definition of the INT‑CTXT game, a successful forgery must satisfy two conditions:
- \(c^{\dagger}\) was **not** among the ciphertexts previously returned (the adversary never received a tag for it), and
- \(\mathsf{Vfy}_{k_M}(c^{\dagger}, t^{\dagger}) = \text{accept}\).
If both hold, then \((c^{\dagger}, t^{\dagger})\) is a **valid MAC forgery** for the MAC challenger, because \(c^{\dagger}\) is a new message to the MAC oracle and \(t^{\dagger}\) is a correct tag.  Hence \(\mathcal{G}\) wins the SUF‑CMA game.

The reduction’s success probability satisfies
\[
\operatorname{Adv}^{\mathrm{int	ext{-}ctxt}}_{\mathcal{F}}(\lambda)
\le \operatorname{Adv}^{\mathrm{su	ext{-}cma}}_{\mathcal{G}}(\lambda).
\]
Since \(\Pi_M\) is SUF‑CMA secure, the RHS is negligible, implying that any forgery advantage for EtM must be negligible.

---
### 3. Conclusion
Combining the two parts, we have shown:
- **Confidentiality:** Any IND‑CPA adversary against EtM would break the IND‑CPA security of the underlying encryption.
- **Integrity:** Any INT‑CTXT adversary against EtM would break the SUF‑CMA security of the underlying MAC.
Because both reductions are polynomial‑time and lose at most a negligible factor, the EtM construction satisfies both IND‑CPA and INT‑CTXT security for *any* IND‑CPA encryption scheme and any SUF‑CMA MAC scheme.

Therefore **Encrypt‑then‑MAC is generically secure**: it yields an authenticated‑encryption scheme without requiring any additional properties of the component primitives.
