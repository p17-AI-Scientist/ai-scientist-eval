# Question E

Let
\[
\sigma_0=\sigma_{zero}[x\mapsto 1],
\]
so initially \(x=1\) and \(y=0\). Define
\[
\sigma_1=\sigma_0[x\mapsto -1]
\]
after executing \(x:=x-2\), and
\[
\sigma_2=\sigma_1[y\mapsto 3]=\sigma_0[x\mapsto -1][y\mapsto 3]
\]
after executing \(y:=y+3\).

The relevant derivation is, in abbreviated form:

\[
\frac{
  \frac{
    \frac{
      \langle x:=x-2,\sigma_0\rangle\to\sigma_1
      \qquad
      \langle y:=y+3,\sigma_1\rangle\to\sigma_2
    }{
      \langle x:=x-2;\ y:=y+3,\sigma_0\rangle\to\sigma_2
    }
    \qquad
    \frac{}{\langle \texttt{while }x>0\texttt{ do }\cdots,\sigma_2\rangle\to\sigma_2}
  }{
    \langle \texttt{while }x>0\texttt{ do }\cdots,\sigma_0\rangle\to\sigma_2
  }
  \qquad
  \frac{}{\langle \texttt{while }y=0\texttt{ do }\cdots,\sigma_2\rangle\to\sigma_2}
}{
  \langle \texttt{while }y=0\texttt{ do }\cdots,\sigma_0\rangle\to\sigma_2
}
\]

The state \(\sigma_0\) appears in the following transitions:

1. In the outer \(\mathrm{WhT}_{NS}\) conclusion:
   \[
   \langle \texttt{while }y=0\texttt{ do }\cdots,\sigma_0\rangle\to\sigma_2.
   \]
2. In the inner \(\mathrm{WhT}_{NS}\) conclusion:
   \[
   \langle \texttt{while }x>0\texttt{ do }\cdots,\sigma_0\rangle\to\sigma_2.
   \]
3. In the \(\mathrm{Seq}_{NS}\) conclusion for the inner-loop body:
   \[
   \langle x:=x-2;\ y:=y+3,\sigma_0\rangle\to\sigma_2.
   \]
4. In the \(\mathrm{Ass}_{NS}\) conclusion for the first assignment:
   \[
   \langle x:=x-2,\sigma_0\rangle\to\sigma_1.
   \]

The state \(\sigma_0\) does not appear on the right-hand side of any transition, since \(\sigma_1\neq\sigma_0\) and \(\sigma_2\neq\sigma_0\). Hence it appears exactly

\[
\boxed{4}
\]

times in the derivation tree.
