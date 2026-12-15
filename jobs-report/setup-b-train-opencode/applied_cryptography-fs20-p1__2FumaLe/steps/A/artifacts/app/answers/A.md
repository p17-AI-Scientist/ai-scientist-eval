# Problem 1 – Question A

**Claim.**  Let \(F : \{0,1\}^k \times \mathcal{X} \to \mathcal{T}\) be a pseudorandom function.  Define a MAC scheme \(\Pi = (\text{KeyGen},\text{Tag},\text{Ver})\) by

* \(\text{KeyGen}(1^k)\) picks a uniform key \(K\gets\{0,1\}^k\).
* \(\text{Tag}_K(M) = F(K,M)\).
* \(\text{Ver}_K(M,T)\) outputs \(1\) iff \(T = F(K,M)\).

We prove that \(\Pi\) is **strongly unforgeable** (SUF‑CMA) in the model where the adversary receives only Tag queries (no verification oracle).  The security bound is expressed in terms of the PRF‑advantage of a distinguished adversary \(B\).

---

## Proof sketch

Let \(\mathcal{A}\) be any (probabilistic polynomial‑time) MAC adversary that makes at most \(q\) Tag queries and finally outputs a set of \(t\) forgery pairs
\[ (M_1,T_1),\dots,(M_t,T_t). \]
The adversary wins the strong‑unforgeability game if for every \(i\) either:
* \(M_i\) was never queried to the Tag oracle, **or**
* \(M_i\) was queried but \(T_i \neq \text{Tag}_K(M_i)\).

We construct a PRF adversary \(B\) that uses \(\mathcal{A}\) as a sub‑routine.  The goal of \(B\) is to distinguish the real PRF family \(F(K,\cdot)\) from a truly random function \(R:\mathcal{X}\to\mathcal{T}\).

### Construction of \(B\)
1. \(B\) receives oracle access to a function \(\mathcal{O}\) that is either
   * \(\mathcal{O}(x) = F(K,x)\) for a random secret key \(K\) (the **real** case), or
   * \(\mathcal{O}(x) = R(x)\) where \(R\) is a uniformly random function (the **random** case).
2. \(B\) runs \(\mathcal{A}\) and answers every Tag query \(M\) made by \(\mathcal{A}\) with the value \(\mathcal{O}(M)\).  This is a perfectly faithful simulation of the MAC Tag oracle because the MAC’s Tag algorithm is exactly \(F(K,\cdot)\).
3. After \(\mathcal{A}\) terminates, \(B\) receives the forgery set \((M_i,T_i)_{i=1}^t\).
4. \(B\) checks whether any pair is a **valid strong forgery** with respect to \(\mathcal{O}\): i.e. for some \(i\), either \(M_i\) was never queried and \(T_i = \mathcal{O}(M_i)\), or \(M_i\) was queried but \(T_i \neq \mathcal{O}(M_i)\).
5. If such a pair exists, \(B\) outputs ``real''; otherwise it outputs ``random''.

### Analysis of \(B\)
* **If the oracle is the real PRF** (i.e., \(\mathcal{O}=F(K,\cdot)\)): the simulation is *exactly* the MAC game.  Therefore the probability that \(B\) outputs ``real'' equals the strong‑forgery advantage of \(\mathcal{A}\):
  \[ \Pr[ B^{F(K,\cdot)} \text{ outputs ``real''} ] = \Pr[ \mathcal{A} \text{ wins the MAC game} ] = \operatorname{Adv}^{\text{SUF}}_{\Pi}(\mathcal{A}). \]
* **If the oracle is a truly random function** (i.e., \(\mathcal{O}=R\)): the values \(\mathcal{O}(M)\) returned to \(\mathcal{A}\) are independent uniform elements of \(\mathcal{T}\) for each distinct query.
  - For a fresh message \(M\) that \(\mathcal{A}\) never queried, the chance that it can output a valid tag \(T = R(M)\) is exactly \(1/|\mathcal{T}|\).
  - For a previously queried message \(M\), the only way to produce a *strong* forgery is to output a tag different from the one it received; the probability of guessing such a different tag that still equals \(R(M)\) is 0, because the tag already equals \(R(M)\).  Hence the chance of a successful strong forgery on a repeated message is zero.

  Using a union bound over the \(t\) forgery attempts we obtain
  \[ \Pr[ B^{R} \text{ outputs ``real''} ] \le \frac{t}{|\mathcal{T}|}. \]
  (If we allow the adversary to output multiple forgeries, the bound becomes \(t/|\mathcal{T}|\); in the usual textbook setting \(t\le q+1\).)

### Relating the two probabilities
By definition of PRF advantage, for any distinguisher \(B\) we have
\[ \big| \Pr[ B^{F(K,\cdot)} \text{ outputs ``real''} ] - \Pr[ B^{R} \text{ outputs ``real''} ] \big| \le \operatorname{Adv}^{\text{PRF}}_{F}(B). \]
Plugging the expressions above gives
\[ \operatorname{Adv}^{\text{SUF}}_{\Pi}(\mathcal{A}) \le \operatorname{Adv}^{\text{PRF}}_{F}(B) + \frac{t}{|\mathcal{T}|}. \]
If we bound \(t \le q+1\) (the adversary can output at most one extra forgery after \(q\) Tag queries), we obtain a concrete security bound
\[ \boxed{ \operatorname{Adv}^{\text{SUF}}_{\Pi}(\mathcal{A}) \le \operatorname{Adv}^{\text{PRF}}_{F}(B) + \frac{q+1}{|\mathcal{T}|}. }\]

---

## Remarks
* The reduction is tight: the PRF adversary runs \(\mathcal{A}\) unchanged and therefore its runtime is essentially that of \(\mathcal{A}\) plus a negligible overhead.
* The term \(1/|\mathcal{T}|\) is the standard “birthday‑free” bound that appears when a MAC tag is a direct PRF output.  For typical choices, e.g. \(\mathcal{T}=\{0,1\}^{n}\) with \(n\ge 128\), this term is negligible.
* The proof does not require a verification oracle for the MAC adversary; the verification step is implicit in the definition of a strong forgery.

Thus, a MAC obtained by tagging with a PRF is strongly unforgeable, with advantage bounded by the PRF advantage plus a negligible collision‑type term.
