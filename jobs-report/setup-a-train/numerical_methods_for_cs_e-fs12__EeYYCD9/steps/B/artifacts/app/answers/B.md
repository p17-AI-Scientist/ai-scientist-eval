```matlab
function X = mateqsolve(A, S)
% MATEQSOLVE Solves X' * A * X = S for upper triangular X.
%
%   A, S : symmetric positive definite matrices of the same size
%   X    : upper triangular solution with positive diagonal entries
%
% The function uses the Cholesky decompositions
%       A = RA' * RA,    S = RS' * RS,
% with RA, RS upper triangular and positive diagonal.  Then
%       X = RA \ RS
% satisfies X' * A * X = S.

    RA = chol(A);   % RA upper triangular, A = RA' * RA
    RS = chol(S);   % RS upper triangular, S = RS' * RS

    X = RA \ RS;    % equivalent to solving RA * X = RS
end
```

**Reasoning.**  
Let
\[
A=R_A^\top R_A,\qquad S=R_S^\top R_S
\]
be the Cholesky decompositions with upper triangular factors having positive diagonal entries. Such decompositions exist uniquely because \(A\) and \(S\) are symmetric positive definite. Define
\[
X=R_A^{-1}R_S.
\]
Since the inverse of an upper triangular matrix is upper triangular and the product of upper triangular matrices is upper triangular, \(X\) is upper triangular. Moreover, its diagonal entries are positive because \(R_A^{-1}\) and \(R_S\) have positive diagonal entries. Then
\[
X^\top A X
=(R_A^{-1}R_S)^\top R_A^\top R_A(R_A^{-1}R_S)
=R_S^\top R_S
=S.
\]
Thus \(X\) solves \(X^\top A X=S\). This is the normalized solution with positive diagonal entries, which is unique by the Cholesky uniqueness argument from Question A.

In MATLAB, `chol(A)` returns the upper triangular factor \(R_A\) such that \(A=R_A^\top R_A\), and `chol(S)` returns \(R_S\) such that \(S=R_S^\top R_S\). Therefore the normalized solution is computed as
\[
X = R_A^{-1}R_S,
\]
implemented efficiently by the triangular solve `X = RA \ RS`.
