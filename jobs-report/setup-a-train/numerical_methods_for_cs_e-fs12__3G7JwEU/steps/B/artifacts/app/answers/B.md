Let  
\[
F(\mathbf{x},\lambda)=
\begin{pmatrix}
(\mathbf A+\lambda \mathbf I)\mathbf x-\mathbf b\\[1mm]
\|\mathbf x\|_2^2-\lambda
\end{pmatrix}.
\]
For a fixed scalar \(\lambda\) such that \(\mathbf A+\lambda \mathbf I\) is invertible, the first block equation gives
\[
(\mathbf A+\lambda \mathbf I)\mathbf x=\mathbf b
\quad\Longrightarrow\quad
\mathbf x(\lambda)=(\mathbf A+\lambda \mathbf I)^{-1}\mathbf b.
\]
Substituting this expression into the second equation
\[
\|\mathbf x\|_2^2-\lambda=0
\]
yields the scalar nonlinear equation
\[
\psi(\lambda)
=
\left\|(\mathbf A+\lambda \mathbf I)^{-1}\mathbf b\right\|_2^2-\lambda
=0.
\]
Equivalently,
\[
\psi(\lambda)
=
\mathbf b^T(\mathbf A+\lambda \mathbf I)^{-2}\mathbf b-\lambda.
\]
Thus the solutions of the reduced problem satisfy \(\psi(\lambda)=0\), and for any zero \(\lambda_*\) the corresponding vector is
\[
\mathbf x_*=(\mathbf A+\lambda_*\mathbf I)^{-1}\mathbf b,
\]
provided \(\mathbf A+\lambda_*\mathbf I\) is invertible. Since \(\lambda=\|\mathbf x\|_2^2\ge 0\), the relevant zeros satisfy \(\lambda_*\ge 0\). For s.p.d. \(\mathbf A\), the matrix \(\mathbf A+\lambda \mathbf I\) is invertible for every \(\lambda\ge 0\).

In the Matlab signature below, the scalar argument \(x\) represents the scalar unknown \(\lambda\).

```matlab
function y = psi(A, b, x)
    % Evaluate psi(x) = ||(A + x*I)^{-1} b||_2^2 - x
    % Here x is the scalar lambda in the reduced scalar equation.

    n = size(A, 1);
    I = speye(n);                  % preserves sparsity if A is sparse
    v = (A + x*I) \ b;             % v = (A + x*I)^{-1} b
    y = (v' * v) - x;              % squared 2-norm minus x
end
```
