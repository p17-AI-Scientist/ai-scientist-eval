# Question D

The rule \(\mathrm{Ass}_{NS}\) is applied **2 times**.

Starting from
\[
\sigma_0=\sigma_{zero}[x\mapsto 1],
\]
we have \(y=0\), so the outer loop condition \(y=0\) is true and the outer loop is entered. Inside it, the inner loop condition \(x>0\) is true because \(x=1\). The inner loop body is
\[
x:=x-2;\ y:=y+3.
\]
This body is executed once, and it contains exactly two assignment statements:

1. \(x:=x-2\) is evaluated using \(\mathrm{Ass}_{NS}\), giving
   \[
   \sigma_1=\sigma_0[x\mapsto 1-2]=\sigma_0[x\mapsto -1].
   \]

2. \(y:=y+3\) is then evaluated using \(\mathrm{Ass}_{NS}\), giving
   \[
   \sigma_2=\sigma_1[y\mapsto 0+3]=\sigma_0[x\mapsto -1][y\mapsto 3].
   \]

After this, the inner loop condition \(x>0\) is false, since \(x=-1\), so the inner loop terminates. The outer loop condition \(y=0\) is also false, since \(y=3\), so the outer loop terminates. No further assignment is executed.

Thus the derivation tree contains exactly

\[
\boxed{2}
\]

applications of the rule \(\mathrm{Ass}_{NS}\).
