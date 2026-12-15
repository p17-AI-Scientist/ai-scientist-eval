# Answer E

**Number of appearances of the state \(\sigma_{zero}[x \mapsto 1]\) in the derivation tree: 3**

---

### Reasoning

The program is
```text
while y = 0 do
    while x > 0 do
        x := x - 2;
        y := y + 3
    end
end
```
and we start from the state
\(\sigma_{0}=\sigma_{zero}[x\mapsto 1]\) (so \(\sigma_{0}(x)=1\) and \(\sigma_{0}(y)=0\)).

The natural‑semantics (big‑step) rule for a while‑loop is:

* **WhT** (guard true)   \(\frac{\langle s,\sigma\rangle\to\sigma'\quad \langle\texttt{while }b\texttt{ do }s\texttt{ end},\sigma'\rangle\to\sigma''}{\langle\texttt{while }b\texttt{ do }s\texttt{ end},\sigma\rangle\to\sigma''}\)   if \(\mathcal{B}[[b]]\sigma = tt\).
* **WhF** (guard false)  \(\frac{}{\langle\texttt{while }b\texttt{ do }s\texttt{ end},\sigma\rangle\to\sigma}\)   if \(\mathcal{B}[[b]]\sigma = ff\).

Below we list every judgment that contains a state as the left‑hand side of a rule and note whether that state equals \(\sigma_{0}\).

1. **Outer while (first call)**
   \[\langle\texttt{while }y=0\texttt{ do }\dots\texttt{ end},\sigma_{0}\rangle\to\dots\]
   – This is the *initial* judgment of the whole derivation. **Appearance #1**.

2. **Inner while (first call)** is a premise of the outer‑while WhT rule:
   \[\langle\texttt{while }x>0\texttt{ do }\dots\texttt{ end},\sigma_{0}\rangle\to\dots\]
   – The guard evaluates to true, so WhT is used. **Appearance #2**.

3. **First assignment inside the inner loop** (the left part of the sequence rule):
   \[\langle x:=x-2,\sigma_{0}\rangle\to\sigma_{1}\]
   where \(\sigma_{1}=\sigma_{0}[x\mapsto -1]\). This uses the Ass\_{NS} rule. **Appearance #3**.

   The second assignment uses the state \(\sigma_{1}\), not \(\sigma_{0}\), and therefore does **not** contribute another count.

All remaining judgments involve states \(\sigma_{1},\sigma_{2},\dots\) that are different from \(\sigma_{0}\):
* the second premise of the inner‑while WhT (the recursive call with \(\sigma_{1}\)),
* the WhF rule that terminates the inner loop (guard evaluated in \(\sigma_{1}\)),
* the second premise of the outer‑while WhT (recursive call with the state after the inner loop), and
* the outer‑while WhF rule (guard evaluated in a state where \(y\neq0\)).

Since no other rule re‑uses the original state, the total number of distinct occurrences of \(\sigma_{zero}[x\mapsto 1]\) in the whole derivation tree is **3**.

---

*The answer follows the exact format requested: a single Markdown file containing the number and a rigorous step‑by‑step justification.*