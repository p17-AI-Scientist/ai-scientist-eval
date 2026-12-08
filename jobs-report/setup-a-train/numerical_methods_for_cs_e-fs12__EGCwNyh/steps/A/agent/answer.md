# Question A: Existence and uniqueness

Strictly speaking, as stated, the equation does **not** determine a unique upper triangular \(X\), since one may change signs in the diagonal. For example, when \(n=1\), the equation is
\[
a x^2=s,\qquad a,s>0,
\]
so \(x=\pm\sqrt{s/a}\) are two solutions.

The correct uniqueness statement is for the **Cholesky-type** factor with positive diagonal: there exists a unique upper triangular \(X\) with positive diagonal satisfying
\[
X^\top A X=S.
\]
More generally, all solutions are obtained from this one by multiplying its rows by arbitrary signs; hence there are \(2^n\) solutions if no positivity condition is imposed.

We prove the positive-diagonal version.

---

Since \(A\) is symmetric positive definite, it has a Cholesky factorization
\[
A=R^\top R,
\]
where \(R\in\mathbb R^{n,n}\) is upper triangular with positive diagonal entries. In particular, \(R\) is invertible.

Similarly, since \(S\) is symmetric positive definite, it has a Cholesky factorization
\[
S=U^\top U,
\]
where \(U\) is upper triangular with positive diagonal entries.

Define
\[
X=R^{-1}U.
\]
Because both \(R^{-1}\) and \(U\) are upper triangular, \(X\) is upper triangular. Since \(R^{-1}\) and \(U\) have positive diagonal entries, \(X\) also has positive diagonal entries. Moreover,
\[
X^\top A X
=(R^{-1}U)^\top (R^\top R)(R^{-1}U)
=U^\top R^{-\top}R^\top R\,R^{-1}U
=U^\top U
=S.
\]
Thus a solution with positive diagonal exists.

To prove uniqueness, suppose \(X_1,X_2\) are upper triangular with positive diagonal and satisfy
\[
X_1^\top A X_1=S=X_2^\top A X_2.
\]
Using \(A=R^\top R\), set
\[
Y_i=R X_i,\qquad i=1,2.
\]
Then \(Y_i\) is upper triangular, has positive diagonal, and
\[
Y_i^\top Y_i=S.
\]
In particular,
\[
Y_1^\top Y_1=Y_2^\top Y_2.
\]
Since \(Y_2\) is invertible, let
\[
Q=Y_1Y_2^{-1}.
\]
Then \(Q\) is upper triangular, and
\[
Q^\top Q
=Y_2^{-\top}Y_1^\top Y_1Y_2^{-1}
=Y_2^{-\top}Y_2^\top Y_2Y_2^{-1}
=I.
\]
Thus \(Q\) is an upper triangular orthogonal matrix. An upper triangular orthogonal matrix is necessarily diagonal with diagonal entries \(\pm1\). Since \(Y_1\) and \(Y_2\) both have positive diagonal entries, the diagonal entries of \(Q=Y_1Y_2^{-1}\) are positive. Therefore \(Q=I\), so \(Y_1=Y_2\).

Finally,
\[
R X_1=Y_1=Y_2=R X_2,
\]
and since \(R\) is invertible, \(X_1=X_2\). Hence the positive-diagonal upper triangular solution is unique.

If the positivity of the diagonal is not required, then after obtaining the positive-diagonal solution \(X_0\), every solution is of the form
\[
X=D X_0,
\]
where \(D=\operatorname{diag}(\varepsilon_1,\dots,\varepsilon_n)\) with \(\varepsilon_i\in\{\pm1\}\). Hence there are \(2^n\) solutions in that case.
