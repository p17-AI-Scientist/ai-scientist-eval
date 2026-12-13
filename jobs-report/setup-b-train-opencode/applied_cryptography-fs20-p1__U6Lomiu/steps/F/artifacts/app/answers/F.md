# Problem 1 – Question F

## Carter‑Wegman MAC construction
*Key generation* – Sample two independent keys
\[K_1 \xleftarrow{\$} \mathcal{K},\qquad K_2 \xleftarrow{\$} \mathcal{K} .\]
*Tag algorithm* – On a fresh nonce \(N\in\mathcal{N}\) and a message \(M\in\mathcal{M}\) output
\[\operatorname{Tag}_{K_1,K_2}(M,N) \;=\; F(K_1,N) \;+\; H(K_2,M)\tag{1}\]
where ``+`` is a group operation on the tag space \(\mathcal{T}\) and ``−`` denotes its inverse.  The verification algorithm recomputes the right‑hand side and checks equality.

The security proof proceeds by a game‑hop analysis.  The adversary \(\mathcal{A}\) receives a tagging oracle that, for each query \((M,N)\) with a **fresh** nonce \(N\), returns the value in (1).  After at most \(q\) queries, \(\mathcal{A}\) outputs a purported forgery \((M^*,N^*,T^*)\).  The adversary wins if
\[T^* = F(K_1,N^*) + H(K_2,M^*)\] 
and the pair \((M^*,N^*)\) was never given to the oracle (strong unforgeability).

We consider two mutually exclusive cases.

---

### Case (i): Fresh nonce – \(N^*\) was **not** used in any tagging query
Because the nonce is fresh, the value \(F(K_1,N^*)\) has never been revealed to the adversary.  The tag can be rewritten as
\[T^* \;=\; F(K_1,N^*) \;+\; H(K_2,M^*) .\]
The term \(H(K_2,M^*)\) is fixed once the key \(K_2\) is chosen, but it is independent of the unknown PRF output.  Hence producing a valid tag for a fresh nonce is equivalent to **predicting the PRF output** on a point never seen before.

We can construct a PRF distinguisher \(B\) that forwards the adversary’s tagging queries to its own oracle (which is either the real PRF \(F(K_1,\cdot)\) or a random function).  When \(\mathcal{A}\) finally outputs \((M^*,N^*,T^*)\), \(B\) checks whether \(T^* \ominus H(K_2,M^*)\) equals the oracle’s response on \(N^*\).  If the oracle is the real PRF, the success probability is exactly the forging advantage of \(\mathcal{A}\) in this case.  If the oracle is a random function, the value \(F(K_1,N^*)\) is uniform and independent of everything the adversary knows, so the best strategy is to guess it, succeeding with probability \(1/|\mathcal{T}|\).  Consequently the contribution of this case to the overall advantage is bounded by the PRF distinguishing advantage \(\operatorname{Adv}^{\text{PRF}}_{F}(B)\) plus a negligible guessing term.

---

### Case (ii): Re‑used nonce – \(N^*\) **was** used in a previous tagging query
Assume the adversary queried the oracle on some message \(M\) with the same nonce \(N\) and received the tag
\[T = F(K_1,N) + H(K_2,M).\]
Now the forgery uses the *same* nonce \(N\) but a *different* message \(M^*\neq M\); otherwise the pair would not be new.
Subtracting the two equations eliminates the unknown PRF term:
\[T^* \;\ominus\; T = \bigl(F(K_1,N)+H(K_2,M^*)\bigr) \;\ominus\; \bigl(F(K_1,N)+H(K_2,M)\bigr) = H(K_2,M^*) \;\ominus\; H(K_2,M).\]
Thus a successful forgery requires the adversary to produce a **difference** of two DUHF outputs that equals a value \(\delta\) of its choosing (namely \(T^*\ominus T\)).
By definition of an \(\epsilon\)-difference‑unpredictable hash function, for any fixed \(\delta\) and any distinct messages \(M,M^*\) we have
\[\Pr_{K_2}\bigl[ H(K_2,M^*) \;\ominus\; H(K_2,M) = \delta \bigr] \le \epsilon .\]
Therefore, even after seeing the tag for \((M,N)\), the probability that the adversary can correctly guess the required difference for a new message is at most \(\epsilon\).  This bound holds regardless of the PRF value, because the PRF cancels out.

---

## Putting the two cases together
Let \(\mathcal{A}\) be any PPT forging adversary.  Partition its success probability into the two disjoint events described above:
\[\operatorname{Adv}^{\text{SUF‑CMA‑N}}_{\text{CW}}(\mathcal{A})
   = \Pr[\text{success with fresh nonce}] + \Pr[\text{success with reused nonce}].\]
The first term is bounded by the PRF advantage (plus a negligible \(1/|\mathcal{T}|\) guess), the second term is bounded by \(\epsilon\).  Hence, for a concrete reduction we obtain
\[
\operatorname{Adv}^{\text{SUF‑CMA‑N}}_{\text{CW}}(\mathcal{A})
   \le \operatorname{Adv}^{\text{PRF}}_{F}(B) + \epsilon + \frac{1}{|\mathcal{T}|}.
\]
Since \(F\) is a secure PRF and \(H\) is an \(\epsilon\)-DUHF with negligible \(\epsilon\), the right‑hand side is negligible, proving that the Carter‑Wegman MAC is **strongly unforgeable**.

---

### High‑level intuition
* **Fresh nonce:** the adversary faces an unknown PRF value; forging reduces to breaking the PRF.
* **Re‑used nonce:** the PRF component cancels, leaving only the difference of two DUHF outputs; forging reduces to breaking the \(\epsilon\)-DUHF property.
Because the construction forces the adversary into one of these two hard problems, the overall scheme inherits security from both underlying primitives.

---

**Thus the Carter‑Wegman MAC is secure: any successful forgery either breaks the PRF or violates the \(\epsilon\)-difference‑unpredictability of the hash function.**
