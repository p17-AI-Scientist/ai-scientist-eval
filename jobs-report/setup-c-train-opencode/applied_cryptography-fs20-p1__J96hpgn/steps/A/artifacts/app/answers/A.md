# Problem 1 – Question A

**Claim.**  Let \(F : \{0,1\}^k \times \mathcal{X} \to \mathcal{T}\) be a pseudorandom function (PRF).  Define a MAC scheme \(\Pi = (\text{KeyGen},\text{Tag},\text{Ver})\) by

- \(\text{KeyGen}(1^k)\) chooses a random key \(K \gets \{0,1\}^k\).
- \(\text{Tag}_K(M) = F(K,M)\) for any message \(M \in \mathcal{X}\).
- \(\text{Ver}_K(M,T)\) outputs *accept* iff \(T = F(K,M)\).

We show that \(\Pi\) is **strongly unforgeable** (SUF‑CMA) under the standard PRF assumption.

---

## Proof sketch

Let \(A\) be any probabilistic polynomial‑time (PPT) MAC adversary that is given the key \(K\) via a Tag oracle and eventually outputs a set of forgery pairs \((M_i, T_i)\).  The adversary wins the SUF game if for every pair \((M_i,T_i)\) either

1. \(M_i\) was never queried to the Tag oracle **or**
2. \(M_i\) was queried, but \(T_i \neq \text{Tag}_K(M_i)\).

(Thus the adversary must produce a *new* valid tag for some previously queried message.)

We construct a PPT distinguisher \(B\) that uses \(A\) as a sub‑routine to break the PRF security of \(F\).

### Distinguisher \(B\)
1. \(B\) receives oracle access to a function \(G(\cdot)\) which is either
   - a true PRF: \(G(\cdot) = F(K,\cdot)\) for a random secret \(K\), or
   - a truly random function \(R(\cdot)\) mapping \(\mathcal{X}\) to \(\mathcal{T}\).
2. \(B\) runs \(A\) and **answers every Tag query** \(M\) made by \(A\) with the value \(G(M)\).
3. When \(A\) terminates and outputs a list of candidate forgeries \(\{(M_j,T_j)\}_j\), \(B\) checks each pair:
   - If \(M_j\) was never queried to \(G\) **or**
   - If \(M_j\) was queried but \(T_j \neq G(M_j)\),
   then \(B\) declares "*PRF output*" (i.e., it is a successful forgery).
   - Otherwise \(B\) declares "*random function*".

### Analysis
- **If the oracle is a PRF** (real world):
  The interaction between \(A\) and \(B\) is *exactly* the SUF‑CMA experiment for the MAC scheme because the Tag oracle answers with \(F(K,\cdot)\) and the verification condition is precisely \(T = F(K,M)\).  Hence the probability that \(B\) outputs "PRF" equals \(\Pr[\text{SUF‑CMA}^{\Pi}(A) = 1]\), i.e. the MAC‑forge advantage \(\text{Adv}^{\text{mac}}_\Pi(A)\).

- **If the oracle is a truly random function** (ideal world):
  The tags given to \(A\) are independent uniform values in \(\mathcal{T}\).  Because \(A\) never sees the verification oracle, the only way to output a valid forgery is to guess the exact tag that the random function would output on a *new* message (case 1) or on a previously queried message (case 2).  In both cases the probability of guessing a correct tag is at most \(1/|\mathcal{T}|\) per attempted forgery.  Since \(A\) outputs at most one forgery that matters, we have
  \[\Pr[\text{B outputs PRF} \mid \text{oracle}=R] \le \frac{1}{|\mathcal{T}|} \le \text{negl}(k).\]

Therefore the distinguishing advantage of \(B\) is
\[\text{Adv}^{\text{prf}}_F(B) = \big|\Pr[\text{B outputs PRF}\mid G=F(K,\cdot)] - \Pr[\text{B outputs PRF}\mid G=R]\big|
   = \text{Adv}^{\text{mac}}_\Pi(A) - \text{negl}(k).\]
Re‑arranging gives the concrete bound
\[\boxed{\text{Adv}^{\text{mac}}_\Pi(A) \le \text{Adv}^{\text{prf}}_F(B) + \frac{1}{|\mathcal{T}|}.}\]
Since \(|\mathcal{T}| = 2^{n}\) for an \(n\)-bit tag, the extra term is negligible.  Consequently, any PPT MAC adversary with advantage \(\epsilon\) yields a PRF adversary with advantage at least \(\epsilon - 2^{-n}\).  By the PRF security assumption, \(\epsilon\) must be negligible, proving that the MAC is strongly unforgeable.

---

## Concrete security statement
Let \(A\) be any PPT MAC adversary that makes at most \(q\) Tag queries and outputs a single forgery.  Construct \(B\) as above; \(B\) makes at most \(q\) queries to its PRF oracle.  Then
\[
\Pr[\text{SUF‑CMA}^{\Pi}(A)=1] \;\le\; \text{Adv}^{\text{prf}}_{F}(B) \;+\; \frac{1}{2^{n}}.
\]
The term \(1/2^{n}\) accounts for the trivial probability of correctly guessing a tag when the oracle is random.  This gives a **tight reduction**: the MAC advantage is bounded by the PRF advantage up to the negligible collision term.

Hence the MAC construction from a PRF is strongly unforgeable.
