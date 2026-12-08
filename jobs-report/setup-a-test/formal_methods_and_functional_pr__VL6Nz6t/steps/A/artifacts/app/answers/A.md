# Question A

The rule \(\mathrm{WhF}_{NS}\) is applied **2 times**.

Starting from \(\sigma_0=\sigma_{zero}[x\mapsto 1]\), we have initially \(x=1\) and \(y=0\).

For the inner loop
\[
\texttt{while } x>0 \texttt{ do } (x:=x-2;\ y:=y+3) \texttt{ end},
\]
the first test \(x>0\) is true, so \(\mathrm{WhT}_{NS}\) is used. After executing the body, the state becomes
\[
\sigma_1=\sigma_0[x\mapsto -1][y\mapsto 3].
\]
Now \(x=-1\), so the inner-loop test \(x>0\) is false. Hence the inner loop terminates using \(\mathrm{WhF}_{NS}\). This is the first application of \(\mathrm{WhF}_{NS}\).

After the inner loop finishes, we return to the outer loop
\[
\texttt{while } y=0 \texttt{ do } \cdots \texttt{ end}.
\]
In state \(\sigma_1\), we have \(y=3\), so the test \(y=0\) is false. Thus the outer loop terminates using \(\mathrm{WhF}_{NS}\). This is the second application of \(\mathrm{WhF}_{NS}\).

Therefore, the total number of applications of \(\mathrm{WhF}_{NS}\) in the derivation tree is
\[
\boxed{2}.
\]
