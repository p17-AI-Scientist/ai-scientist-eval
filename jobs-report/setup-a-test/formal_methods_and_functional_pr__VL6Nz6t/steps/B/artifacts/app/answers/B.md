# Question B

The rule \(\mathrm{WhT}_{NS}\) is applied **2 times**.

Starting from the state
\[
\sigma_0=\sigma_{zero}[x\mapsto 1],
\]
we have initially \(y=0\) and \(x=1\).

First, for the outer loop
\[
\texttt{while } y=0 \texttt{ do } \cdots \texttt{ end},
\]
the test \(y=0\) is true in \(\sigma_0\). Hence the outer loop is entered using \(\mathrm{WhT}_{NS}\). This is the first application of \(\mathrm{WhT}_{NS}\).

Inside the outer loop, we execute the inner loop
\[
\texttt{while } x>0 \texttt{ do } (x:=x-2;\ y:=y+3) \texttt{ end}
\]
in state \(\sigma_0\), where \(x=1\). Since \(x>0\) is true, the inner loop is entered using \(\mathrm{WhT}_{NS}\). This is the second application of \(\mathrm{WhT}_{NS}\).

Executing the body gives
\[
x:=x-2 \quad\text{so } x=-1,
\]
and then
\[
y:=y+3 \quad\text{so } y=3.
\]
Thus the new state is
\[
\sigma_1=\sigma_0[x\mapsto -1][y\mapsto 3].
\]
In this state, the inner loop condition \(x>0\) is false, so the inner loop terminates using \(\mathrm{WhF}_{NS}\), not \(\mathrm{WhT}_{NS}\). Returning to the outer loop, the state is still \(\sigma_1\), where \(y=3\). Hence the outer loop condition \(y=0\) is false, so the outer loop terminates using \(\mathrm{WhF}_{NS}\), not \(\mathrm{WhT}_{NS}\).

Therefore the derivation tree contains exactly
\[
\boxed{2}
\]
applications of the rule \(\mathrm{WhT}_{NS}\).
