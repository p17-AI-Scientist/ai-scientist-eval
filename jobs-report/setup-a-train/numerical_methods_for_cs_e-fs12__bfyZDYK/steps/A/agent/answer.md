# Answer A

Strictly speaking, uniqueness as stated is false: if \(X\) is a solution, then \(-X\) is also an upper triangular solution, since
\[
(-X)^\top A(-X)=X^\top A X.
\]
Thus the best possible statement is: a solution always exists, and it is unique once its diagonal is required to be positive. Under the standard Cholesky normalization, the unique positive-diagonal solution is given below. Without that normalization there are \(2^n\) solutions.

Let
\[
A=R_A^\top R_A,\qquad S=R_S^\top R_S
\]
be the Cholesky decompositions, where \(R_A,R_S\) are upper triangular with positive diagonal entries.

## Existence and uniqueness with positive diagonal

Define
\[
X_+=R_A^{-1}R_S.
\]
Since upper triangular matrices are closed under inversion and multiplication, \(X_+\) is upper triangular. Its diagonal entries are positive because the diagonal entries of \(R_A^{-1}\) and \(R_S\) are positive. Moreover,
\[
X_+^\top A X_+
=(R_A^{-1}R_S)^\top (R_A^\top R_A)(R_A^{-1}R_S)
=R_S^\top R_S
=S.
\]
Hence \(X_+\) is a solution.

To prove uniqueness among upper triangular solutions with positive diagonal, suppose \(X\) and \(Y\) are two such solutions. Set
\[
M=R_A X,\qquad N=R_A Y.
\]
Then \(M,N\) are upper triangular with positive diagonal, and
\[
M^\top M=N^\top N=S.
\]
By uniqueness of the Cholesky factor of the positive definite matrix \(S\), we must have \(M=N\). Since \(R_A\) is invertible, \(X=Y\). Therefore the positive-diagonal solution is unique, namely
\[
\boxed{X=R_A^{-1}R_S.}
\]

## All solutions without the positivity condition

For every sign vector \(\varepsilon=(\varepsilon_1,\dots,\varepsilon_n)\in\{\pm1\}^n\), let
\[
D_\varepsilon=\operatorname{diag}(\varepsilon_1,\dots,\varepsilon_n).
\]
Then
\[
X_\varepsilon=R_A^{-1}D_\varepsilon R_S
\]
is upper triangular, and
\[
X_\varepsilon^\top A X_\varepsilon
=R_S^\top D_\varepsilon R_A^{-\top}R_A^\top R_A R_A^{-1}D_\varepsilon R_S
=R_S^\top D_\varepsilon^2 R_S
=R_S^\top R_S
=S.
\]
Thus each sign choice produces a solution. They are all distinct, since \(R_A^{-1}\) and \(R_S\) are invertible.

Conversely, let \(X\) be any upper triangular solution and set \(M=R_A X\). Then \(M\) is upper triangular and \(M^\top M=S\). Its diagonal entries are nonzero; indeed, for each leading principal block \(M_k\),
\[
(M_k)^\top (A_k)\,(M_k)=S_k,
\]
so \(\det(M_k)\ne0\). Hence \(\operatorname{diag}(M)\) has well-defined signs. Let \(D=\operatorname{diag}(\operatorname{sign}M_{ii})\). Then \(DM\) has positive diagonal and
\[
(DM)^\top(DM)=M^\top D^2 M=M^\top M=S.
\]
By Cholesky uniqueness, \(DM=R_S\), so \(M=D R_S\), and therefore
\[
X=R_A^{-1}D R_S.
\]
Thus all real upper triangular solutions are exactly
\[
\boxed{\{\,R_A^{-1}D_\varepsilon R_S:\ \varepsilon_i=\pm1\,\}.}
\]
There are \(2^n\) of them. The unique solution with positive diagonal is the Cholesky-normalized one,
\[
\boxed{X=R_A^{-1}R_S.}
\]

So equation (5) always has an upper triangular solution; it is unique only after imposing a positive-diagonal normalization. Without that convention, uniqueness is false.
