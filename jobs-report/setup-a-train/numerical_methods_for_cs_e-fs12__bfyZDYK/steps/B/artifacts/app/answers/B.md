```matlab
function X = mateqsolve(A, S)
% MATEQSOLVE Solves X' * A * X = S for upper triangular X.
% A and S are assumed to be symmetric positive definite.
%
% The returned solution has positive diagonal entries, i.e. it is the
% Cholesky-normalized solution described in Question A.

    RA = chol(A);   % Upper triangular, A = RA' * RA
    RS = chol(S);   % Upper triangular, S = RS' * RS

    % Solve RA * X = RS, so X = RA^{-1} * RS.
    X = RA \ RS;
end
```

## Reasoning

For symmetric positive definite \(A\), Matlab's `chol(A)` returns an upper triangular matrix \(R_A\) with positive diagonal entries such that

\[
A = R_A^\top R_A.
\]

Similarly,

\[
S = R_S^\top R_S
\]

with \(R_S\) upper triangular and positive diagonal.

Choose

\[
X = R_A^{-1} R_S.
\]

Since both \(R_A^{-1}\) and \(R_S\) are upper triangular, their product \(X\) is upper triangular. Its diagonal entries are positive because the diagonal entries of \(R_A^{-1}\) and \(R_S\) are positive. Moreover,

\[
X^\top A X
=
(R_A^{-1}R_S)^\top (R_A^\top R_A)(R_A^{-1}R_S)
=
R_S^\top R_A^{-\top} R_A^\top R_A R_A^{-1} R_S
=
R_S^\top R_S
=
S.
\]

Thus \(X = R_A^{-1}R_S\) satisfies equation (5). By the uniqueness argument from Question A, this is the unique upper triangular solution with positive diagonal entries.

The Matlab expression `RA \ RS` solves the triangular system

\[
R_A X = R_S
\]

for \(X\), i.e. it computes \(X = R_A^{-1}R_S\) without forming the inverse explicitly.
