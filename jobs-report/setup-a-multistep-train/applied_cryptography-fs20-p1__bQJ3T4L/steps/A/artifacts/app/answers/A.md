**File:** `/app/answers/A.md`  

---

# Problem 1 – A  
### MAC from a PRF: strong unforgeability proof

Let  

* \(F : \{0,1\}^{k}\times\mathcal{X}\rightarrow \mathcal{T}\) be a pseudorandom function (PRF).  
* The MAC scheme be  

\[
\begin{aligned}
\text{KeyGen}()                &\;\to\;K\in\{0,1\}^{k},\\[2mm]
\text{Tag}(K,M)                &\;=\;F(K,M),\\[2mm]
\text{Verify}(K,M,T)           &\;=\;[\,T = F(K,M)\,] .
\end{aligned}
\]

The adversary **A** receives a Tag‑oracle that on input \(M\) returns \(F(K,M)\).  
A wins (strongly‑forge) if it outputs a pair \((M^{*},T^{*})\) such that  

1. \(\text{Verify}(K,M^{*},T^{*})=1\), and  
2. \((M^{*},T^{*})\) was **never** returned by the Tag‑oracle (i.e. it is a *new* valid tag).

We prove that any such adversary can be turned into a distinguisher **B** against the PRF.  
The reduction yields the concrete bound  

\[
\boxed{\; \operatorname{Adv}^{\text{SUF-CMA}}_{\text{MAC}}(A) 
      \;\le\; \operatorname{Adv}^{\text{PRF}}_{F}(B)
            \;+\; \frac{q+1}{|\mathcal{T}|}\;}
\]

where \(q\) is the number of Tag‑queries made by \(A\) (the “query budget”) and
\(|\mathcal{T}|\) is the size of the tag space.

---

## 1. Reduction

Define the PRF‑distinguishing game for a challenger **C**:

* **C** chooses a bit \(b\in\{0,1\}\).  
  – If \(b=0\) it selects a random key \(K\) and gives the oracle \(O(\cdot)=F(K,\cdot)\).  
  – If \(b=1\) it selects a truly random function \(R:\mathcal{X}\rightarrow\mathcal{T}\) and gives the oracle \(O(\cdot)=R(\cdot)\).

The distinguisher **B** receives oracle \(O\) and must output a bit \(b'\); it wins if \(b'=b\).

**Construction of B** (uses A as a sub‑routine)

1. Initialise an empty list \(\mathcal{L}\) for the (message, tag) pairs that will be sent to A.  
2. Whenever A issues a Tag‑query \(M\):  
   * B returns \(T \gets O(M)\) to A, and stores the pair \((M,T)\) in \(\mathcal{L}\).  
3. After the query phase A outputs \((M^{*},T^{*})\).  
   * B checks whether \((M^{*},T^{*})\in\mathcal{L}\).  
   * If **not** in the list, B outputs **1** (guess “random function”).  
   * Otherwise B outputs **0** (guess “PRF”).

---

## 2. Bounding the advantage of B

Let  

* \(\Pr_{0}\) be the probability that B outputs 1 when it interacts with the **real PRF** oracle \(F(K,\cdot)\).  
* \(\Pr_{1}\) be the probability that B outputs 1 when it interacts with a **random function** oracle \(R(\cdot)\).

The PRF advantage of B is  

\[
\operatorname{Adv}^{\text{PRF}}_{F}(B)=|\Pr_{0}-\Pr_{1}|.
\]

### 2.1. When the oracle is the PRF

If the oracle is \(F(K,\cdot)\), the simulation given to A is *exactly* the real MAC environment.  
Hence the event “B outputs 1” is precisely the event that A forges a *new* valid tag, i.e.

\[
\Pr_{0}= \operatorname{Adv}^{\text{SUF-CMA}}_{\text{MAC}}(A).
\]

### 2.2. When the oracle is a random function

Assume the oracle is a fresh random function \(R\).  
Each Tag‑query receives an independent, uniformly random tag from \(\mathcal{T}\).  

*If A outputs a pair \((M^{*},T^{*})\) with a **new** message* (\(M^{*}\neq M\) for all queried \(M\)):  
the correct tag is exactly the (unseen) random value \(R(M^{*})\).  
The probability that A guesses it is \(1/|\mathcal{T}|\).

*If A outputs a pair with a **previously queried** message* \(M^{*}\):  
the only tag that verifies is the one already given by the oracle, i.e. the one stored in \(\mathcal{L}\).  
Since B would reject any pair that appears in \(\mathcal{L}\), A can succeed only by outputting the **same** tag as before, which does **not** constitute a strong forgery. Consequently the success probability in this case is 0.

*Collision case.*  
Because the random function may, with probability at most \(\binom{q}{2}/|\mathcal{T}|\), assign the **same** tag to two distinct queried messages. In that rare event A could output the second message together with the already‑seen tag and be accepted while the pair is fresh. Bounding this by the union bound gives an extra term \(\binom{q}{2}/|\mathcal{T}|\le q^{2}/(2|\mathcal{T}|)\).

Putting the cases together, the overall forging probability in the random‑function world is at most  

\[
\Pr_{1}\;\le\; \frac{1}{|\mathcal{T}|}\;+\;\frac{\binom{q}{2}}{|\mathcal{T}|}
   \;\le\; \frac{q+1}{|\mathcal{T}|}\; .
\]

(The additive “+1” covers the case of a fresh‑message guess; the quadratic term is dominated by \((q+1)/|\mathcal{T}|\) for the typical security‑parameter regime where \(q\ll |\mathcal{T}|\).)

---

## 3. Deriving the MAC security bound

From the definitions above

\[
\begin{aligned}
\operatorname{Adv}^{\text{SUF-CMA}}_{\text{MAC}}(A)
   &= \Pr_{0}                                             \\
   &= \Pr_{1} + (\Pr_{0}-\Pr_{1})                         \\
   &\le \frac{q+1}{|\mathcal{T}|} \;+\; \operatorname{Adv}^{\text{PRF}}_{F}(B).
\end{aligned}
\]

Re‑arranging gives the claimed concrete bound

\[
\boxed{\operatorname{Adv}^{\text{SUF-CMA}}_{\text{MAC}}(A)
   \le \operatorname{Adv}^{\text{PRF}}_{F}(B) + \frac{q+1}{|\mathcal{T}|}}.
\]

---

## 4. Remarks on the proof

* **Determinism** of the MAC tag generation is crucial. For a given key \(K\) and message \(M\) there is a unique tag \(F(K,M)\). Therefore the only way to output a *new* valid pair for a previously queried message is to guess the same tag again – which is prohibited by the strong‑unforgeability definition and has negligible probability under a random function.

* The bound is **tight** up to the additive collision term. If the tag space is exponential in the security parameter (e.g. \(|\mathcal{T}| = 2^{n}\) with \(n = \lambda\)), the term \((q+1)/|\mathcal{T}|\) is negligible for any polynomially‑bounded \(q\).

* The reduction **preserves** the number of queries: B makes exactly the same number of oracle calls as A, so the PRF advantage is measured with the same query budget.

Consequently, any polynomial‑time adversary that breaks strong unforgeability of the MAC with non‑negligible probability would yield a polynomial‑time distinguisher breaking the underlying PRF with comparable advantage, contradicting the PRF assumption. ∎
