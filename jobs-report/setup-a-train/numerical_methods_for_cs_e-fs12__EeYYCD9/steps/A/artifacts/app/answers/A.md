Let  
\[
A=R_A^\top R_A,\qquad S=R_S^\top R_S
\]
be the Cholesky decompositions of the symmetric positive definite matrices \(A\) and \(S\), where \(R_A,R_S\) are upper triangular with strictly positive diagonal entries. Such decompositions exist and are unique.

We first prove uniqueness in the standard normalized class of upper triangular matrices with positive diagonal. Define
\[
X_0:=R_A^{-1}R_S.
\]
Since the product and inverse of upper triangular matrices are upper triangular, \(X_0\) is upper triangular; its diagonal entries are positive because the diagonals of \(R_A^{-1}\) and \(R_S\) are positive. Moreover,
\[
X_0^\top A X_0
= (R_A^{-1}R_S)^\top R_A^\top R_A (R_A^{-1}R_S)
= R_S^\top R_A^{-\top}R_A^\top R_A R_A^{-1}R_S
= R_S^\top R_S
= S.
\]
Hence \(X_0\) is a solution.

To prove uniqueness in this class, suppose \(X\) is upper triangular with positive diagonal and satisfies
\[
X^\top A X=S.
\]
Set
\[
Y:=R_A X.
\]
Then \(Y\) is upper triangular with positive diagonal, and
\[
Y^\top Y
=X^\top R_A^\top R_A X
=X^\top A X
=S
=R_S^\top R_S.
\]
Thus \(Y\) and \(R_S\) are two upper triangular Cholesky factors, both with positive diagonal, of the same positive definite matrix \(S\). By uniqueness of the Cholesky decomposition, \(Y=R_S\). Therefore
\[
R_A X=R_S,
\]
so
\[
X=R_A^{-1}R_S=X_0.
\]
This proves existence and uniqueness in the normalized class.

\medskip

\noindent\textbf{Remark on the statement as written.}
If no positivity condition on the diagonal of \(X\) is imposed, uniqueness is false. Indeed, let
\[
D=\operatorname{diag}(\delta_1,\dots,\delta_n),\qquad \delta_i\in\{-1,1\}.
\]
Then every
\[
X_D=R_A^{-1}D R_S
\]
is upper triangular and satisfies
\[
X_D^\top A X_D
=R_S^\top D^\top R_A^{-\top}R_A^\top R_A R_A^{-1}D R_S
=R_S^\top D^2 R_S
=R_S^\top R_S
=S.
\]
Conversely, if \(X\) is any upper triangular solution and \(Y=R_A X\), then \(Y^\top Y=R_S^\top R_S\). Let \(D=\operatorname{diag}(\operatorname{sgn}(Y_{11}),\dots,\operatorname{sgn}(Y_{nn}))\). Then \(DY\) is upper triangular with positive diagonal, and
\[
(DY)^\top(DY)=Y^\top Y=R_S^\top R_S.
\]
By Cholesky uniqueness, \(DY=R_S\), hence \(Y=D R_S\), and therefore
\[
X=R_A^{-1}D R_S.
\]
Thus, as written, there are generally \(2^n\) upper triangular solutions, corresponding to the \(2^n\) diagonal sign choices \(D\). For example, for \(n=1\),
\[
x^2=\frac{S}{A}
\]
has the two solutions \(x=\pm\sqrt{S/A}\).

Hence the unique normalized solution, as suggested by the Cholesky decomposition, is
\[
\boxed{X=R_A^{-1}R_S,}
\]
where \(A=R_A^\top R_A\) and \(S=R_S^\top R_S\) are the upper Cholesky decompositions with positive diagonals. Without the positive-diagonal normalization, existence holds but uniqueness fails.
