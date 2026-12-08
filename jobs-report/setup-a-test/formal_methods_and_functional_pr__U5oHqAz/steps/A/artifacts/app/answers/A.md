# Question A

The rule \(\text{WhF}_{NS}\) is applied **2 times** in the derivation tree.

Reasoning:

Let \(\sigma_1 = \sigma_{zero}[x \mapsto 1]\). Then \(\sigma_1(x)=1\) and \(\sigma_1(y)=0\).

- For the outer loop, initially \(y=0\), so the condition \(y=0\) is true. Thus \(\text{WhT}_{NS}\) is used.
- The body of the outer loop is the inner loop. Initially \(x=1\), so \(x>0\) is true, and \(\text{WhT}_{NS}\) is used for the inner loop.
- Executing the inner body:
  \[
  x := x-2
  \]
  changes \(x\) to \(-1\), and then
  \[
  y := y+3
  \]
  changes \(y\) to \(3\).
- The inner loop is then evaluated again. Since now \(x=-1\), the condition \(x>0\) is false, so \(\text{WhF}_{NS}\) is applied once for the inner loop.
- The outer loop is then evaluated again. Since now \(y=3\), the condition \(y=0\) is false, so \(\text{WhF}_{NS}\) is applied once for the outer loop.

Therefore, \(\text{WhF}_{NS}\) appears exactly twice.

\[
\boxed{2}
\]
