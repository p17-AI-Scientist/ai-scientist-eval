# Problem 1 – Question A

**Claim.**  Let \(F : \{0,1\}^k \times \mathcal{X} \rightarrow \mathcal{T}\) be a pseudorandom function.  Define a MAC scheme \(\Pi = (\text{Tag},\text{Ver})\) by
\[
\text{Tag}(K,M) = F(K,M) ,\qquad \text{Ver}(K,M,T) = \begin{cases}1 & \text{if } T = F(K,M)\\0 & \text{otherwise}\end{cases}
\]
Then \(\Pi\) is **strongly unforgeable** (SUF‑CMA) in the model where the adversary has only a tagging oracle.  Moreover, for any MAC forger \(A\) making at most \(q\) tag queries we can construct a PRF distinguisher \(B\) such that
\[
\Adv^{\text{SUF}}_{\Pi}(A) \leq \Adv^{\text{PRF}}_{F}(B) + \frac{1}{|\mathcal{T}|}\,,
\]
where \(\Adv^{\text{PRF}}_{F}(B)\) is the advantage of \(B\) in distinguishing \(F\) from a truly random function, and \(|\mathcal{T}|\) is the size of the tag space.

---

## Proof Sketch

1. **Reduction set‑up.**
   - The PRF challenger gives \(B\) oracle access to a function \(\mathcal{O}\).  Either \(\mathcal{O}=F(K,\cdot)\) for a uniform \(K\in \{0,1\}^k\) (the *real* world) or \(\mathcal{O}\) is a random function \(R:\mathcal{X}\rightarrow\mathcal{T}\) (the *random* world).
   - \(B\) runs \(A\) as a sub‑routine.  Whenever \(A\) asks for a tag on a message \(M\), \(B\) answers with \(\mathcal{O}(M)\).  Thus \(A\) receives exactly the same view it would have in the real MAC experiment when \(\mathcal{O}=F(K,\cdot)\), and the view of a *random‑function* MAC when \(\mathcal{O}=R\).

2. **Forging event.**
   - After at most \(q\) tag queries, \(A\) outputs a pair \((M^*,T^*)\).
   - \(B\) checks whether \(T^* = \mathcal{O}(M^*)\).  If the equality holds, \(B\) outputs "real"; otherwise it outputs "random".
   - Note that \(B\) never aborts and always produces an answer for the PRF game.

3. **Analysis in the real world.**
   - When \(\mathcal{O}=F(K,\cdot)\) the simulation is perfect, i.e. the distribution of \((M^*,T^*)\) is exactly that of the MAC‑forge experiment.  Hence
   \[
   \Pr[ B\text{ outputs "real"}\mid \text{real}] = \Pr[ \text{A forges a valid MAC} ] = \Adv^{\text{SUF}}_{\Pi}(A).
   \]

4. **Analysis in the random‑function world.**
   - Here \(\mathcal{O}=R\) is a uniformly random function.  The tags returned to \(A\) are independent uniform values in \(\mathcal{T}\) and are unrelated to the underlying key (there is none).
   - For \(A\) to succeed, it must output a pair \((M^*,T^*)\) such that \(T^* = R(M^*)\).
   - If \(M^*\) coincides with a previously queried message, the tag \(R(M^*)\) is already known to \(A\); however, because the MAC is deterministic, this does **not** constitute a *strong* forgery (the adversary would merely repeat a known valid pair, which is forbidden in the definition of strong unforgeability).  Therefore, a successful strong forgery must have \(M^*\) *new* (or reuse a message with a *different* tag, which is impossible because the tag is unique).  For a fresh \(M^*\) the value \(R(M^*)\) is an independent uniform element of \(\mathcal{T}\).  Hence the probability that \(A\) guesses it correctly is at most \(1/|\mathcal{T}|\).
   - Consequently
   \[
   \Pr[ B\text{ outputs "real"}\mid \text{random}] \le \frac{1}{|\mathcal{T}|}.
   \]

5. **Bounding the PRF advantage.**
   By definition of PRF advantage for \(B\):
   \[
   \Adv^{\text{PRF}}_{F}(B) = \big| \Pr[ B\text{ outputs "real"}\mid \text{real}] - \Pr[ B\text{ outputs "real"}\mid \text{random}] \big|.
   \]
   Substituting the two probabilities from steps 3 and 4 gives
   \[
   \Adv^{\text{PRF}}_{F}(B) \ge \Adv^{\text{SUF}}_{\Pi}(A) - \frac{1}{|\mathcal{T}|}.
   \]
   Rearranging yields the concrete security bound
   \[
   \Adv^{\text{SUF}}_{\Pi}(A) \le \Adv^{\text{PRF}}_{F}(B) + \frac{1}{|\mathcal{T}|}.
   \]

6. **Conclusion.**
   The reduction shows that any MAC adversary that breaks strong unforgeability can be turned into a PRF distinguisher with essentially the same advantage, up to an additive term of \(1/|\mathcal{T}|\) which is negligible for typical tag sizes (e.g., \(|\mathcal{T}| = 2^{128}\)).  Therefore, assuming \(F\) is a secure PRF, the MAC defined by \(\text{Tag}(K,M)=F(K,M)\) is strongly unforgeable.

---

**Remark.**  The proof works even though the MAC adversary does not receive a verification oracle; the reduction only needs the tagging oracle, which is exactly what the MAC security experiment provides.
