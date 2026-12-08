The rule \(\text{WhT}_{NS}\) is applied **2 times** in the derivation tree.

Reasoning:

Let \(\sigma_1=\sigma_{zero}[x\mapsto 1]\), so \(\sigma_1(x)=1\) and \(\sigma_1(y)=0\).

- The outer loop is first evaluated in \(\sigma_1\). Since \(y=0\) is true, the outer loop uses \(\text{WhT}_{NS}\) once.
- Its body is the inner loop. In the state \(\sigma_1\), we have \(x=1>0\), so the inner loop also uses \(\text{WhT}_{NS}\) once.
- Executing the inner body gives
  \[
  x:=x-2 \quad\Rightarrow\quad x=-1,
  \]
  and then
  \[
  y:=y+3 \quad\Rightarrow\quad y=3.
  \]
- The inner loop is then evaluated again, but now \(x=-1\), so \(x>0\) is false and \(\text{WhF}_{NS}\) is used.
- After the inner loop finishes, the outer loop is evaluated again in the new state where \(y=3\). Since \(y=0\) is false, \(\text{WhF}_{NS}\) is used.

Thus \(\text{WhT}_{NS}\) occurs once for the inner loop and once for the outer loop, for a total of

\[
\boxed{2}.
\]
