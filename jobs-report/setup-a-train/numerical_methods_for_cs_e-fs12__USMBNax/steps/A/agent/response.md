

# Newton Iteration for System (2)

Let $z = (x^T, \lambda)^T \in \mathbb{R}^{n+1}$ denote the concatenated vector of unknowns. We define the residual function $F: \mathbb{R}^{n+1} \to \mathbb{R}^{n+1}$ by
$$
F(z) = \begin{pmatrix} F_1(x, \lambda) \\ F_2(x, \lambda) \end{pmatrix} = \begin{pmatrix} (A + \lambda I)x - b \\ x^T x - \lambda \end{pmatrix}.
$$
The goal is to find $z^*$ such that $F(z^*) = 0$. The Newton method constructs a sequence $\{z_k\}$ by linearizing $F$ at each iterate.

## 1. Jacobian Matrix
The Newton iteration requires the Jacobian matrix $J_F(z) = \frac{\partial F}{\partial z} \in \mathbb{R}^{(n+1)\times(n+1)}$. We compute the partial derivatives block-wise:

- For $F_1(x, \lambda) = (A + \lambda I)x - b = Ax + \lambda x - b$:
  $$
  \frac{\partial F_1}{\partial x} = A + \lambda I \in \mathbb{R}^{n \times n}, \qquad \frac{\partial F_1}{\partial \lambda} = x \in \mathbb{R}^n.
  $$
- For $F_2(x, \lambda) = \|x\|_2^2 - \lambda = x^T x - \lambda$:
  $$
  \frac{\partial F_2}{\partial x} = 2x^T \in \mathbb{R}^{1 \times n}, \qquad \frac{\partial F_2}{\partial \lambda} = -1 \in \mathbb{R}.
  $$

Assembling these blocks yields the full Jacobian:
$$
J_F(x, \lambda) = \begin{pmatrix} A + \lambda I & x \\ 2x^T & -1 \end{pmatrix}.
$$

## 2. Newton Step Formulation
Given an iterate $z_k = (x_k^T, \lambda_k)^T$, Newton's method computes $z_{k+1} = z_k + \Delta z_k$, where $\Delta z_k = (\Delta x_k^T, \Delta \lambda_k)^T$ is the solution to the linear system
$$
J_F(z_k) \Delta z_k = -F(z_k).
$$
Substituting the explicit forms of $J_F$ and $F$, we obtain:
$$
\begin{pmatrix} A + \lambda_k I & x_k \\ 2x_k^T & -1 \end{pmatrix} \begin{pmatrix} \Delta x_k \\ \Delta \lambda_k \end{pmatrix} = -\begin{pmatrix} (A + \lambda_k I)x_k - b \\ \|x_k\|_2^2 - \lambda_k \end{pmatrix} = \begin{pmatrix} b - (A + \lambda_k I)x_k \\ \lambda_k - \|x_k\|_2^2 \end{pmatrix}.
$$
Let $r_k = b - (A + \lambda_k I)x_k$ denote the residual of the first $n$ equations. The system expands to the two coupled block equations:
\begin{align}
    (A + \lambda_k I) \Delta x_k + x_k \Delta \lambda_k &= r_k, \tag{1} \\
    2x_k^T \Delta x_k - \Delta \lambda_k &= \lambda_k - \|x_k\|_2^2. \tag{2}
\end{align}

## 3. Efficient Solution via Block Elimination
Since $A$ is symmetric positive definite (s.p.d.) and $\lambda = \|x\|_2^2 \ge 0$ at any solution of (2), the matrix $A + \lambda_k I$ remains s.p.d. (and hence invertible) in a neighborhood of the root. We can eliminate $\Delta x_k$ using (1):
$$
\Delta x_k = (A + \lambda_k I)^{-1} \left( r_k - x_k \Delta \lambda_k \right). \tag{3}
$$
Substituting (3) into (2) yields a scalar equation for $\Delta \lambda_k$:
$$
2x_k^T (A + \lambda_k I)^{-1} \left( r_k - x_k \Delta \lambda_k \right) - \Delta \lambda_k = \lambda_k - \|x_k\|_2^2.
$$
Rearranging terms to isolate $\Delta \lambda_k$:
$$
\left( 1 + 2x_k^T (A + \lambda_k I)^{-1} x_k \right) \Delta \lambda_k = 2x_k^T (A + \lambda_k I)^{-1} r_k + \lambda_k - \|x_k\|_2^2.
$$
Define the Schur complement scalar
$$
s_k := 1 + 2x_k^T (A + \lambda_k I)^{-1} x_k.
$$
Because $A$ is s.p.d., $(A + \lambda_k I)^{-1}$ is also s.p.d., which implies $x_k^T (A + \lambda_k I)^{-1} x_k \ge 0$. Hence, $s_k \ge 1 > 0$, guaranteeing that $\Delta \lambda_k$ is well-defined and given by
$$
\Delta \lambda_k = \frac{2x_k^T (A + \lambda_k I)^{-1} r_k + \lambda_k - \|x_k\|_2^2}{s_k}. \tag{4}
$$
Finally, compute $\Delta x_k$ using (3) and update the iterates:
$$
x_{k+1} = x_k + \Delta x_k, \quad \lambda_{k+1} = \lambda_k + \Delta \lambda_k.
$$

## 4. Complete Iterative Scheme
To maintain numerical stability and exploit the sparsity of $A$, each Newton step $k$ is implemented as follows:

1. **Residual:** Compute $r_k = b - (A + \lambda_k I)x_k$.
2. **Auxiliary solves:** Solve $(A + \lambda_k I) w_k = r_k$ for $w_k$, and $(A + \lambda_k I) v_k = x_k$ for $v_k$. (These can be solved efficiently using preconditioned conjugate gradients due to the s.p.d. and sparse structure.)
3. **Scalar quantities:** Compute $s_k = 1 + 2x_k^T w_k$ and $\rho_k = x_k^T w_k$.
4. **Update $\lambda$:** $\Delta \lambda_k = \dfrac{2\rho_k + \lambda_k - \|x_k\|_2^2}{s_k}$.
5. **Update $x$:** $\Delta x_k = w_k - \Delta \lambda_k v_k$.
6. **New iterate:** $x_{k+1} = x_k + \Delta x_k$, $\quad \lambda_{k+1} = \lambda_k + \Delta \lambda_k$.

This formulation reduces the $(n+1)\times(n+1)$ Newton step to two linear systems with the $n\times n$ s.p.d. matrix $A + \lambda_k I$, making it computationally feasible for large-scale sparse problems while preserving the quadratic local convergence rate of Newton's method.