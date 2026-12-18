# Question F – Security of the Carter‑Wegman MAC  

The Carter‑Wegman MAC is defined by two keyed primitives  

* a pseudorandom function \(F : \mathcal{K}_1 \times \mathcal{N} \rightarrow \mathcal{T}\);  
* an \(\varepsilon\)-difference‑unpredictable hash function (DUHF)  
  \(H : \mathcal{K}_2 \times \mathcal{M} \rightarrow \mathcal{T}\),

where \(\mathcal{N}\) is the nonce space, \(\mathcal{M}\) the message space and \((\mathcal{T},+)\) a group.  
For keys \((K_1,K_2)\) the tagging algorithm is  

\[
\operatorname{Tag}_{K_1,K_2}(N,M) \;=\; F(K_1,N) \;+\; H(K_2,M).
\]

The verification algorithm accepts a pair \((N,M,t)\) iff \(t = F(K_1,N)+H(K_2,M)\).

We argue informally (but with the level of rigor required in an exam) why this construction is **strongly unforgeable**.  
Let an adversary \(\mathcal{A}\) obtain tags for a sequence of oracle queries  

\[
(N_1,M_1),\dots,(N_q,M_q)
\qquad\text{with tags } t_i = F(K_1,N_i)+H(K_2,M_i),
\]

and finally output a candidate forgery \((N^{*},M^{*},t^{*})\).  
We distinguish two exhaustive cases.

---

## 1. Fresh‑nonce forgery  

**Assumption.** The nonce \(N^{*}\) never appeared among the oracle queries \(\{N_i\}_{i=1}^{q}\).

### Reduction to the PRF security

Because the nonce is new, the value \(F(K_1,N^{*})\) has never been revealed to \(\mathcal{A}\).  
If we replace the PRF \(F\) by a truly random function \(\mathcal{R}\!:\mathcal{N}\rightarrow\mathcal{T}\), the values \(\{F(K_1,N_i)\}\) and \(F(K_1,N^{*})\) become independent uniform group elements.  

For a fixed message \(M^{*}\) the tag that the verifier expects is  

\[
t^{*}=F(K_1,N^{*})+H(K_2,M^{*}).
\]

The adversary does **not** know \(F(K_1,N^{*})\); the only way to succeed is to guess it correctly.  
Hence, conditioned on any view of the oracle, the probability that \(\mathcal{A}\) outputs the correct tag is exactly the probability of guessing a uniformly random group element, i.e. \(1/|\mathcal{T}|\).

Consequently, if \(\mathcal{A}\) can forge with non‑negligible advantage, we can build a PRF distinguisher \(\mathcal{B}\) that:

1. runs \(\mathcal{A}\);
2. answers each tag query \((N_i,M_i)\) with \(t_i = \mathcal{O}(N_i)+H(K_2,M_i)\), where \(\mathcal{O}\) is the PRF oracle supplied to \(\mathcal{B}\);
3. outputs **reject** if \(\mathcal{A}\) ever forges on a fresh nonce, and **accept** otherwise.

If the oracle \(\mathcal{O}\) is a PRF, the experiment is the real MAC game; if \(\mathcal{O}\) is a random function, the forger’s success probability on a fresh nonce is exactly \(1/|\mathcal{T}|\).  
Therefore  

\[
\operatorname{Adv}^{\text{SUF-CMA}}_{\text{C‑W}}(\mathcal{A})
\;\le\;
\operatorname{Adv}^{\text{PRF}}_{F}(\mathcal{B})
\;+\;
\frac{1}{|\mathcal{T}|}.
\]

(The term \(1/|\mathcal{T}|\) is negligible for typical group sizes.)

### Use of the DUHF property

The adversary may have obtained values \(H(K_2,M_i)\) for the messages it queried.  
Nevertheless, for a *new* message \(M^{*}\) the value \(H(K_2,M^{*})\) is independent of the previously seen hashes up to the DUHF guarantee:

\[
\forall \delta\in\mathcal{T}\;,\;
\Pr_{K_2}\big[ H(K_2,M^{*}) - H(K_2,M_i) = \delta \big] \le \varepsilon .
\]

Thus even if \(\mathcal{A}\) could predict the difference \(\delta\), the chance of guessing the correct \(\delta\) is bounded by \(\varepsilon\).  
Putting the two reductions together we obtain the bound for the fresh‑nonce case  

\[
\operatorname{Adv}^{\text{SUF-CMA}}_{\text{C‑W}}(\mathcal{A})
\;\le\;
\operatorname{Adv}^{\text{PRF}}_{F}(\mathcal{B}) \;+\; \varepsilon \;+\; \frac{1}{|\mathcal{T}|}.
\]

---

## 2. Re‑used‑nonce forgery  

**Assumption.** The forged nonce equals one that the adversary saw before, i.e. there exists an index \(j\) with \(N^{*}=N_j\).

For the query \((N_j,M_j)\) the adversary received the tag  

\[
t_j = F(K_1,N_j)+H(K_2,M_j).
\]

Because the same nonce is used, the PRF contribution is **identical** in the forged tag:

\[
t^{*}=F(K_1,N_j)+H(K_2,M^{*}).
\]

Consequently the adversary can eliminate the unknown PRF value by computing the difference of the two tags (which it knows after the forgery attempt):

\[
t^{*} - t_j \;=\; H(K_2,M^{*}) - H(K_2,M_j).
\]

Thus forging reduces to *producing the correct difference* between two hash outputs for two *distinct* messages \(M^{*}\neq M_j\).  
By the definition of an \(\varepsilon\)-DUHF, for any fixed \(\delta\in\mathcal{T}\)

\[
\Pr_{K_2}\big[ H(K_2,M^{*}) - H(K_2,M_j) = \delta \big] \le \varepsilon .
\]

Hence, even given all the **previous** hash values (including \(H(K_2,M_j)\)), the adversary’s probability of guessing the needed difference—and therefore of outputting a valid tag—is at most \(\varepsilon\).

Formally, we can construct a DUHF‑breaker \(\mathcal{C}\) that

1. receives the key \(K_2\) (or a black‑box to compute \(H(K_2,\cdot)\));
2. simulates the MAC oracle for \(\mathcal{A}\) using its own access to \(H\) and a random PRF value for each nonce (the PRF value never matters because it cancels);
3. when \(\mathcal{A}\) outputs a forgery with a reused nonce, \(\mathcal{C}\) outputs the *difference* \(\delta = t^{*}-t_j\).

If \(\mathcal{C}\) succeeds, it has produced a value \(\delta\) that occurs with probability at most \(\varepsilon\). Hence  

\[
\operatorname{Adv}^{\text{SUF-CMA}}_{\text{C‑W}}(\mathcal{A})
\;\le\;
\varepsilon
\qquad\text{(re‑used‑nonce case).}
\]

---

## 3. Combining the two cases  

Let \(\mathcal{A}\) be any strong‑forgeability adversary. Denote by  

* \(p_{\text{new}}\) – the probability that its forgery uses a fresh nonce,
* \(p_{\text{old}}\) – the probability that its forgery re‑uses a nonce,  

so that \(p_{\text{new}}+p_{\text{old}} = \operatorname{Adv}^{\text{SUF-CMA}}_{\text{C‑W}}(\mathcal{A})\).

From the analyses above we have  

\[
p_{\text{new}} \le \operatorname{Adv}^{\text{PRF}}_{F}(\mathcal{B}) + \varepsilon + \frac{1}{|\mathcal{T}|},
\qquad
p_{\text{old}} \le \varepsilon .
\]

Therefore the overall advantage of \(\mathcal{A}\) is bounded by  

\[
\boxed{
\operatorname{Adv}^{\text{SUF-CMA}}_{\text{C‑W}}(\mathcal{A})
\;\le\;
\operatorname{Adv}^{\text{PRF}}_{F}(\mathcal{B})
\;+\;
2\varepsilon
\;+\;
\frac{1}{|\mathcal{T}|}.
}
\]

When the PRF advantage is negligible, \(\varepsilon\) is negligible (as required of a DUHF), and the group size \(|\mathcal{T}|\) is exponential in the security parameter, the right‑hand side is negligible. Hence the Carter‑Wegman construction is **strongly unforgeable** as a nonce‑based MAC.

---

### Intuition recap  

* **Fresh nonce** – the attacker is forced to guess a fresh PRF output; the PRF security makes this impossible, while the DUHF guarantees that the hash part does not give any useful correlation.  
* **Re‑used nonce** – the PRF contribution cancels, leaving the adversary to guess the *difference* of two hash outputs on distinct messages; the \(\varepsilon\)-DUHF property ensures this difference is unpredictable beyond \(\varepsilon\).

Thus, in both scenarios the adversary’s success probability is bounded by the sum of the PRF distinguishing advantage and the DUHF predictability bound, establishing the high‑level security of the Carter‑Wegman MAC.
