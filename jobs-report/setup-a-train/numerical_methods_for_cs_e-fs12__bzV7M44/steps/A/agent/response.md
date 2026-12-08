

To formulate the Newton iteration for the non-linear system (2), we first cast it in the standard root-finding form $\mathbf{F}(\mathbf{z}) = \mathbf{0}$ and then derive the Jacobian matrix required for the Newton step.

### 1. Definition of the Non-linear Mapping
Let $\mathbf{z} = \begin{bmatrix} \mathbf{x} \\ \lambda \end{bmatrix} \in \mathbb{R}^{n+1}$ be the vector of unknowns. Define the residual function $\mathbf{F}: \mathbb{R}^{n+1} \to \mathbb{R}^{n+1}$ corresponding to system (2) as:
$$
\mathbf{F}(\mathbf{z}) = \mathbf{F}(\mathbf{x}, \lambda) = 
\begin{bmatrix}
(\mathbf{A} + \lambda \mathbf{I})\mathbf{x} - \mathbf{b} \\
\mathbf{x}^\top \mathbf{x} - \lambda
\end{bmatrix}.
$$
Our goal is to find $\mathbf{z}^*$ such that $\mathbf{F}(\mathbf{z}^*) = \mathbf{0}$.

### 2. Computation of the Jacobian Matrix
Newton's method requires the Jacobian matrix $\mathbf{J}(\mathbf{z}) = \nabla \mathbf{F}(\mathbf{z}) \in \mathbb{R}^{(n+1) \times (n+1)}$. We compute the partial derivatives by partitioning with respect to $\mathbf{x} \in \mathbb{R}^n$ and $\lambda \in \mathbb{R}$:

- Top-left block ($n \times n$): $\displaystyle \frac{\partial}{\partial \mathbf{x}} \left[ (\mathbf{A} + \lambda \mathbf{I})\mathbf{x} - \mathbf{b} \right] = \mathbf{A} + \lambda \mathbf{I}$.
- Top-right block ($n \times 1$): $\displaystyle \frac{\partial}{\partial \lambda} \left[ (\mathbf{A} + \lambda \mathbf{I})\mathbf{x} - \mathbf{b} \right] = \mathbf{x}$.
- Bottom-left block ($1 \times n$): $\displaystyle \frac{\partial}{\partial \mathbf{x}} \left[ \mathbf{x}^\top \mathbf{x} - \lambda \right] = 2\mathbf{x}^\top$.
- Bottom-right block ($1 \times 1$): $\displaystyle \frac{\partial}{\partial \lambda} \left[ \mathbf{x}^\top \mathbf{x} - \lambda \right] = -1$.

Thus, the Jacobian evaluated at a current iterate $(\mathbf{x}^{(k)}, \lambda^{(k)})$ is the bordered matrix:
$$
\mathbf{J}^{(k)} := \mathbf{J}(\mathbf{x}^{(k)}, \lambda^{(k)}) = 
\begin{bmatrix}
\mathbf{A} + \lambda^{(k)} \mathbf{I} & \mathbf{x}^{(k)} \\
2(\mathbf{x}^{(k)})^\top & -1
\end{bmatrix}.
$$

### 3. Newton Iteration Formulation
Given an iterate $\mathbf{z}^{(k)} = (\mathbf{x}^{(k)}, \lambda^{(k)})$, the Newton step $\Delta \mathbf{z}^{(k)} = \begin{bmatrix} \Delta \mathbf{x}^{(k)} \\ \Delta \lambda^{(k)} \end{bmatrix}$ is obtained by solving the linear system:
$$
\mathbf{J}^{(k)} \Delta \mathbf{z}^{(k)} = -\mathbf{F}(\mathbf{z}^{(k)}).
$$
Explicitly, this reads:
$$
\begin{bmatrix}
\mathbf{A} + \lambda^{(k)} \mathbf{I} & \mathbf{x}^{(k)} \\
2(\mathbf{x}^{(k)})^\top & -1
\end{bmatrix}
\begin{bmatrix}
\Delta \mathbf{x}^{(k)} \\
\Delta \lambda^{(k)}
\end{bmatrix}
=
\begin{bmatrix}
\mathbf{b} - (\mathbf{A} + \lambda^{(k)} \mathbf{I})\mathbf{x}^{(k)} \\
\lambda^{(k)} - \|\mathbf{x}^{(k)}\|_2^2
\end{bmatrix}.
$$
After computing $\Delta \mathbf{z}^{(k)}$, the next iterate is updated as:
$$
\mathbf{x}^{(k+1)} = \mathbf{x}^{(k)} + \Delta \mathbf{x}^{(k)}, \qquad \lambda^{(k+1)} = \lambda^{(k)} + \Delta \lambda^{(k)}.
$$

This block-form linear system solved at each step constitutes the complete Newton iteration for the recast non-linear system (2).