# Question G

Let
\[
\sigma_0=\sigma_{zero}[x\mapsto 1],
\]
so initially \(x=1\) and \(y=0\). After executing the inner-loop body we get
\[
\sigma_1=\sigma_0[x\mapsto -1]=\sigma_{zero}[x\mapsto -1]
\]
after \(x:=x-2\), and then
\[
\sigma_2=\sigma_1[y\mapsto 3]=\sigma_{zero}[x\mapsto -1][y\mapsto 3]
\]
after \(y:=y+3\).

The relevant derivation is:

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

Now count the occurrences of \(\sigma_2\):

1. In
   \[
   \langle y:=y+3,\sigma_1\rangle\to\sigma_2,
   \]
   it appears once, on the right.

2. In
   \[
   \langle x:=x-2;\ y:=y+3,\sigma_0\rangle\to\sigma_2,
   \]
   it appears once, on the right.

3. In the inner loop termination
   \[
   \langle \texttt{while }x>0\texttt{ do }\cdots,\sigma_2\rangle\to\sigma_2,
   \]
   it appears twice, once on the left and once on the right.

4. In the inner loop conclusion
   \[
   \langle \texttt{while }x>0\texttt{ do }\cdots,\sigma_0\rangle\to\sigma_2,
   \]
   it appears once, on the right.

5. In the outer loop termination
   \[
   \langle \texttt{while }y=0\texttt{ do }\cdots,\sigma_2\rangle\to\sigma_2,
   \]
   it appears twice, once on the left and once on the right.

6. In the outer loop conclusion
   \[
   \langle \texttt{while }y=0\texttt{ do }\cdots,\sigma_0\rangle\to\sigma_2,
   \]
   it appears once, on the right.

Thus the total number of appearances is
\[
1+1+2+1+2+1=8.
\]

\[
\boxed{8}
\]
