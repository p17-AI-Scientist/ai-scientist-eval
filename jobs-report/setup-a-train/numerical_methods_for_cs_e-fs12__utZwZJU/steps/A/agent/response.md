

### Question A

To formulate the Newton iteration for the non-linear system (2), we first define a vector-valued function $F: \mathbb{R}^{n+1} \to \mathbb{R}^{n+1}$ whose zeros correspond exactly to the solutions of (2). Let $\mathbf{u} = \begin{pmatrix} \mathbf{x} \\ \lambda \end{pmatrix} \in \mathbb{R}^{n+1}$. We define
$$
F(\mathbf{x}, \lambda) = \begin{pmatrix} (\mathbf{A} + \lambda \mathbf{I})\mathbf{x} - \mathbf{b} \\ \|\mathbf{x}\|_2^2 - \lambda \end{pmatrix}.
$$

The Newton iteration for finding a zero of $F$ generates a sequence $\{\mathbf{u}_k\}_{k=0}^\infty$ via the update rule
$$
\mathbf{u}_{k+1} = \mathbf{u}_k + \Delta \mathbf{u}_k,
$$
where the Newton step $\Delta \mathbf{u}_k = \begin{pmatrix} \Delta \mathbf{x}_k \\ \Delta \lambda_k \end{pmatrix}$ is obtained by solving the linear system
$$
J(\mathbf{x}_k, \lambda_k) \, \Delta \mathbf{u}_k = -F(\mathbf{x}_k, \lambda_k),
$$
and $J(\mathbf{x}, \lambda) = DF(\mathbf{x}, \lambda)$ is the Jacobian matrix of $F$.

We compute the Jacobian $J(\mathbf{x}, \lambda)$ by differentiating each component of $F$ with respect to $\mathbf{x}$ and $\lambda$:
- The first component is $f_1(\mathbf{x}, \lambda) = (\mathbf{A} + \lambda \mathbf{I})\mathbf{x} - \mathbf{b} = \mathbf{A}\mathbf{x} + \lambda \mathbf{x} - \mathbf{b}$. Its derivative with respect to $\mathbf{x}$ is $\mathbf{A} + \lambda \mathbf{I}$, and its derivative with respect to $\lambda$ is $\mathbf{x}$.
- The second component is $f_2(\mathbf{x}, \lambda) = \mathbf{x}^T\mathbf{x} - \lambda$. Its derivative with respect to $\mathbf{x}$ is $2\mathbf{x}^T$, and its derivative with respect to $\lambda$ is $-1$.

Assembling these derivatives, the Jacobian matrix is given by
$$
J(\mathbf{x}, \lambda) = \begin{pmatrix} \mathbf{A} + \lambda \mathbf{I} & \mathbf{x} \\ 2\mathbf{x}^T & -1 \end{pmatrix}.
$$

At the $k$-th iteration, given the current iterate $(\mathbf{x}_k, \lambda_k)$, the Newton step $(\Delta \mathbf{x}_k, \Delta \lambda_k)$ is found by solving the following linear system of size $(n+1) \times (n+1)$:
$$
\begin{pmatrix} \mathbf{A} + \lambda_k \mathbf{I} & \mathbf{x}_k \\ 2\mathbf{x}_k^T & -1 \end{pmatrix} \begin{pmatrix} \Delta \mathbf{x}_k \\ \Delta \lambda_k \end{pmatrix} = - \begin{pmatrix} (\mathbf{A} + \lambda_k \mathbf{I})\mathbf{x}_k - \mathbf{b} \\ \|\mathbf{x}_k\|_2^2 - \lambda_k \end{pmatrix} = \begin{pmatrix} \mathbf{b} - (\mathbf{A} + \lambda_k \mathbf{I})\mathbf{x}_k \\ \lambda_k - \|\mathbf{x}_k\|_2^2 \end{pmatrix}.
$$

Explicitly, this system corresponds to the two block equations:
\begin{align}
(\mathbf{A} + \lambda_k \mathbf{I}) \Delta \mathbf{x}_k + \mathbf{x}_k \Delta \lambda_k &= \mathbf{b} - (\mathbf{A} + \lambda_k \mathbf{I}) \mathbf{x}_k, \\
2 \mathbf{x}_k^T \Delta \mathbf{x}_k - \Delta \lambda_k &= \lambda_k - \|\mathbf{x}_k\|_2^2.
\end{align}

Once $(\Delta \mathbf{x}_k, \Delta \lambda_k)$ is computed, the variables are updated as:
$$
\mathbf{x}_{k+1} = \mathbf{x}_k + \Delta \mathbf{x}_k, \quad \lambda_{k+1} = \lambda_k + \Delta \lambda_k.
$$

**Well-posedness remark:** Since $\mathbf{A}$ is symmetric positive definite (s.p.d.) and any solution to (2) satisfies $\lambda = \|\mathbf{x}\|_2^2 \ge 0$, the matrix $\mathbf{A} + \lambda_k \mathbf{I}$ is s.p.d. for non-negative $\lambda_k$. Consequently, the Schur complement of the block $(\mathbf{A} + \lambda_k \mathbf{I})$ in the Jacobian is $-1 - 2\mathbf{x}_k^T(\mathbf{A} + \lambda_k \mathbf{I})^{-1}\mathbf{x}_k$. Because $(\mathbf{A} + \lambda_k \mathbf{I})^{-1}$ is s.p.d., we have $\mathbf{x}_k^T(\mathbf{A} + \lambda_k \mathbf{I})^{-1}\mathbf{x}_k \ge 0$, which implies the Schur complement is strictly negative. Hence, the Jacobian $J(\mathbf{x}_k, \lambda_k)$ is invertible, and the Newton step is uniquely defined at each iteration.