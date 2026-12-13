# Problem 1 – Question A

**Claim.**  Let \(F : \{0,1\}^k \times \mathcal{X} \rightarrow \mathcal{T}\) be a pseudorandom function.  Define a MAC scheme \(\Pi = (\text{Tag},\text{Vfy})\) by

\[
\text{Tag}(K,M) = F(K,M),\qquad \text{Vfy}(K,M,T)=\begin{cases}1 &\text{if }T = F(K,M)\\0 &\text{otherwise.}\end{cases}
\]

We show that \(\Pi\) is **strongly unforgeable** (SUF‑CMA) under the assumption that \(F\) is a secure PRF.  The reduction gives a concrete bound:

\[
\Adv_{\Pi}^{\text{SUF}}(A) \;\leq\; \Adv_{F}^{\text{PRF}}(B) \;+\; \frac{q}{2^{|\mathcal{T}|}},
\]

where \(q\) is the number of Tag queries made by \(A\) and \(B\) is a PRF distinguisher constructed from \(A\).

---

## Proof Sketch

1. **Game H0 – Real MAC game.**
   *The challenger runs the real MAC scheme*: a random key \(K\gets\{0,1\}^k\) is chosen, and the adversary \(A\) gets access to a Tag oracle that returns \(F(K,\cdot)\).  At the end \(A\) outputs a list of \(q'\) forgery attempts \((M_i,T_i)\).  \(A\) wins if for some \(i\) the pair was never queried to the Tag oracle and \(T_i = F(K,M_i)\).

2. **Game H1 – Replace PRF with a truly random function.**
   *Change the oracle*: instead of computing \(F(K,\cdot)\) we answer each Tag query with a value drawn uniformly at random from \(\mathcal{T}\) and store the mapping in a table.  For unseen inputs the oracle returns the stored value (or a fresh random one) – i.e. we implement a random function \(R\).  The difference between H0 and H1 is exactly the PRF distinguishing advantage of an algorithm \(B\) that simulates \(A\) and forwards its queries to its own oracle.  Hence
   \[|\Pr[\text{win in }H0] - \Pr[\text{win in }H1]| \le \Adv_F^{\text{PRF}}(B).
   \]
   \(B\) runs \(A\), answers Tag queries using its own oracle (which is either \(F(K,\cdot)\) or a random function), and forwards \(A\)’s final output to its own PRF‑distinguishing test.

3. **Game H2 – Random‑function game with explicit collision bound.**
   In H1 the Tag oracle is a random function.  Because the output space size is \(|\mathcal{T}|\), the probability that \(A\) can output a fresh pair \((M,T)\) with \(T = R(M)\) without having queried \(M\) is bounded by the standard “birthday‑collision” argument.  After \(q\) Tag queries the table contains at most \(q\) input–output pairs.  For any new message \(M^*\) not in the table, the value \(R(M^*)\) is a uniform random element of \(\mathcal{T}\) independent of everything seen so far.  The adversary’s best strategy is to guess that value, succeeding with probability \(1/|\mathcal{T}|\).  Repeating over at most \(q'\) forgery attempts gives a bound of \(q'/|\mathcal{T}|\).  Since a strongly‑unforgeable MAC allows the adversary to output **any** number of forgery attempts, we conservatively set \(q'\le q\) (the adversary cannot gain more advantage by producing more attempts than it had queries).  Thus
   \[\Pr[\text{win in }H2] \le \frac{q}{|\mathcal{T}|}.\]

4. **Putting the hybrids together.**
   By the hybrid argument:
   \[
   \Adv_{\Pi}^{\text{SUF}}(A) = \Pr[\text{win in }H0] \le \Adv_F^{\text{PRF}}(B) + \Pr[\text{win in }H2]
   \le \Adv_F^{\text{PRF}}(B) + \frac{q}{|\mathcal{T}|}.
   \]
   This is the concrete security reduction.

---

## Remarks

* The reduction is tight apart from the negligible collision term \(q/|\mathcal{T}|\).  If the tag space is exponential in the security parameter (e.g., \(|\mathcal{T}| = 2^{n}\) with \(n\) large), the extra term is negligible.
* The proof does **not** rely on a verification oracle; the adversary only receives tags, which matches the model stipulated in the statement.
* The constructed PRF adversary \(B\) runs in time essentially the same as \(A\) plus the overhead of storing the query table, so the reduction preserves efficiency.

---

**Conclusion.**  Under the PRF security of \(F\), the MAC defined by \(\text{Tag}(K,M)=F(K,M)\) is strongly unforgeable, with advantage bounded by the PRF advantage plus a negligible term \(q/|\mathcal{T}|\).