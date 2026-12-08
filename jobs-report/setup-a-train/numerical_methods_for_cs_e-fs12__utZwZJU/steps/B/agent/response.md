

### Derivation of the Scalar Function $\psi(\lambda)$

We start with the non-linear system of equations (2):
$$
\begin{cases} 
(\mathbf{A} + \lambda \mathbf{I})\mathbf{x} = \mathbf{b}, \\
\|\mathbf{x}\|_2^2 - \lambda = 0.
\end{cases}
$$

Since $\mathbf{A} \in \mathbb{R}^{n,n}$ is symmetric positive definite (s.p.d.), all its eigenvalues are strictly positive. For any $\lambda \ge 0$, the matrix $\mathbf{A} + \lambda \mathbf{I}$ remains s.p.d. and is therefore invertible. We can explicitly solve the first equation for $\mathbf{x}$ in terms of $\lambda$:
$$
\mathbf{x} = (\mathbf{A} + \lambda \mathbf{I})^{-1} \mathbf{b}.
$$

Substituting this expression for $\mathbf{x}$ into the second equation $\|\mathbf{x}\|_2^2 = \lambda$ gives:
$$
\left\| (\mathbf{A} + \lambda \mathbf{I})^{-1} \mathbf{b} \right\|_2^2 = \lambda.
$$

Using the definition of the Euclidean norm $\|\mathbf{v}\|_2^2 = \mathbf{v}^T \mathbf{v}$, we expand the left-hand side:
$$
\left( (\mathbf{A} + \lambda \mathbf{I})^{-1} \mathbf{b} \right)^T \left( (\mathbf{A} + \lambda \mathbf{I})^{-1} \mathbf{b} \right) = \lambda.
$$

Because $\mathbf{A}$ is symmetric, the matrix $\mathbf{A} + \lambda \mathbf{I}$ is also symmetric, and consequently its inverse is symmetric as well. Thus, $((\mathbf{A} + \lambda \mathbf{I})^{-1})^T = (\mathbf{A} + \lambda \mathbf{I})^{-1}$. We can rewrite the equation as:
$$
\mathbf{b}^T (\mathbf{A} + \lambda \mathbf{I})^{-2} \mathbf{b} = \lambda.
$$

We define the scalar function $\psi: \mathbb{R} \mapsto \mathbb{R}$ by moving all terms to one side:
$$
\psi(\lambda) = \mathbf{b}^T (\mathbf{A} + \lambda \mathbf{I})^{-2} \mathbf{b} - \lambda.
$$
The roots of $\psi(\lambda) = 0$ provide the admissible values for $\lambda$, from which the corresponding $\mathbf{x}$ can be recovered.

*(Note: The problem statement provides the MATLAB signature `psi(A, b, x)`, referring to the scalar input as $\mathbf{x}$. In the implementation below, we interpret the input argument `x` as the scalar variable $\lambda$ to maintain consistency with the mathematical derivation.)*

---

### MATLAB Implementation

```matlab
function y = psi(A, b, x)
% PSI evaluates the scalar function psi(lambda) = b'(A + lambda*I)^-2 b - lambda.
% The input argument 'x' in the signature is interpreted as the scalar lambda.
%
% Input:
%   A : Large sparse symmetric positive definite matrix
%   b : Right-hand side vector
%   x : Scalar value for lambda
%
% Output:
%   y : Value of psi at lambda = x

    lambda = x;
    
    % Compute w = (A + lambda*I)^(-1) * b efficiently using backslash.
    % We use speye to ensure the matrix remains sparse during the addition.
    n = size(A, 1);
    w = (A + lambda * speye(n)) \ b;
    
    % Compute b' * (A + lambda*I)^(-2) * b.
    % Note that b' * (A + lambda*I)^(-2) * b = ( (A + lambda*I)^(-1) * b )' * ( (A + lambda*I)^(-1) * b )
    %                                     = w' * w = ||w||^2
    y = w' * w - lambda;
end
```