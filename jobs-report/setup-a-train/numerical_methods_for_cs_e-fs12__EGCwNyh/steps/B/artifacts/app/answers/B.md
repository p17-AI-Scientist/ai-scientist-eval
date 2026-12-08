```matlab
function X = mateqsolve(A, S)
% MATEQSOLVE  Solve X'*A*X = S for upper triangular X.
%
%   A, S must be symmetric positive definite.
%   The returned X is the unique upper triangular solution
%   with positive diagonal entries.

    R = chol(A);   % A = R'*R, R upper triangular
    U = chol(S);   % S = U'*U, U upper triangular
    X = R \ U;     % X = R^{-1} U, an upper triangular matrix

end
```

**Reasoning.**  
Since \(A\) and \(S\) are symmetric positive definite, Matlab's `chol` returns unique upper triangular Cholesky factors with positive diagonal entries:
\[
A=R^\top R,\qquad S=U^\top U.
\]
The matrix \(R\) is invertible. Define
\[
X=R^{-1}U.
\]
Because both \(R^{-1}\) and \(U\) are upper triangular, \(X\) is upper triangular. Moreover,
\[
X^\top A X
=(R^{-1}U)^\top (R^\top R)(R^{-1}U)
=U^\top R^{-\top}R^\top R R^{-1}U
=U^\top U
=S.
\]
Thus `X = R \ U` satisfies the matrix equation. Since the diagonal entries of \(R^{-1}U\) are \(U_{ii}/R_{ii}>0\), this is the unique solution with positive diagonal. The computation uses triangular solves rather than explicitly forming \(R^{-1}\), which is the standard efficient and numerically stable implementation.
