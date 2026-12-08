

# Answer to Question A

To derive the Newton iteration for the nonlinear system 
$$ F(\mathbf{x}) = \left( \mathbf{A} + \|\mathbf{x}\|_2^2 \mathbf{I} \right) \mathbf{x} - \mathbf{b} = \mathbf{0}, $$
we proceed in three steps: define the residual, compute the Jacobian, and formulate the Newton update.

### 1. Jacobian Matrix
First, we expand the residual function using the inner product notation $\|\mathbf{x}\|_2^2 = \mathbf{x}^T \mathbf{x}$:
$$ F(\mathbf{x}) = \mathbf{A}\mathbf{x} + (\mathbf{x}^T \mathbf{x})\mathbf{x} - \mathbf{b}. $$
To find the Jacobian $J_F(\mathbf{x})$, we compute the directional derivative $DF(\mathbf{x})[\mathbf{h}]$ for an arbitrary direction $\mathbf{h} \in \mathbb{R}^n$. Using the product rule for the nonlinear term $(\mathbf{x}^T \mathbf{x})\mathbf{x}$:
$$ DF(\mathbf{x})[\mathbf{h}] = \mathbf{A}\mathbf{h} + (\mathbf{x}^T \mathbf{h})\mathbf{x} + (\mathbf{x}^T \mathbf{x})\mathbf{h}. $$
Recognizing that $(\mathbf{x}^T \mathbf{h})\mathbf{x} = \mathbf{x}(\mathbf{x}^T \mathbf{h}) = (\mathbf{x}\mathbf{x}^T)\mathbf{h}$ and $(\mathbf{x}^T \mathbf{x})\mathbf{h} = (\|\mathbf{x}\|_2^2 \mathbf{I})\mathbf{h}$, we factor out $\mathbf{h}$ to identify the Jacobian matrix:
$$ J_F(\mathbf{x}) = \mathbf{A} + \|\mathbf{x}\|_2^2 \mathbf{I} + 2\mathbf{x}\mathbf{x}^T. $$
Note that $J_F(\mathbf{x})$ is symmetric. Since $\mathbf{A}$ is s.p.d. and $\|\mathbf{x}\|_2^2 \mathbf{I} + 2\mathbf{x}\mathbf{x}^T$ is positive semidefinite, $J_F(\mathbf{x})$ is symmetric positive definite (and thus invertible) for all $\mathbf{x}$.

### 2. Newton Iteration (Linear System Form)
The standard Newton iteration updates the current approximation $\mathbf{x}_k$ by solving the linearized system $J_F(\mathbf{x}_k) \mathbf{d}_k = -F(\mathbf{x}_k)$ for the step $\mathbf{d}_k$, and setting $\mathbf{x}_{k+1} = \mathbf{x}_k + \mathbf{d}_k$.

Substituting our expressions for $J_F$ and $F$, the **concrete Newton linear system** to solve at each iteration $k$ is:
$$ \left( \mathbf{A} + \|\mathbf{x}_k\|_2^2 \mathbf{I} + 2\mathbf{x}_k \mathbf{x}_k^T \right) \mathbf{d}_k = \mathbf{b} - \left( \mathbf{A} + \|\mathbf{x}_k\|_2^2 \mathbf{I} \right) \mathbf{x}_k, $$
followed by the update:
$$ \mathbf{x}_{k+1} = \mathbf{x}_k + \mathbf{d}_k. $$

### 3. Explicit Update Formula (Sherman-Morrison)
Because $\mathbf{A}$ is stated to be large and sparse, explicitly forming the dense rank-1 update $2\mathbf{x}_k\mathbf{x}_k^T$ is computationally undesirable. We can exploit the structure of the linear system using the **Sherman-Morrison formula**. Let $\mathbf{M}_k = \mathbf{A} + \|\mathbf{x}_k\|_2^2 \mathbf{I}$. Since $\mathbf{A}$ is s.p.d. and $\|\mathbf{x}_k\|_2^2 \ge 0$, $\mathbf{M}_k$ is also s.p.d. The linear system becomes $(\mathbf{M}_k + 2\mathbf{x}_k\mathbf{x}_k^T)\mathbf{d}_k = -F(\mathbf{x}_k)$.

Applying the Sherman-Morrison identity $(\mathbf{M} + \mathbf{u}\mathbf{v}^T)^{-1} = \mathbf{M}^{-1} - \frac{\mathbf{M}^{-1}\mathbf{u}\mathbf{v}^T\mathbf{M}^{-1}}{1 + \mathbf{v}^T\mathbf{M}^{-1}\mathbf{u}}$ with $\mathbf{u} = 2\mathbf{x}_k$ and $\mathbf{v} = \mathbf{x}_k$, we obtain an explicit formula for the step $\mathbf{d}_k$ that only requires solving two linear systems with the sparse s.p.d. matrix $\mathbf{M}_k$:

$$ \mathbf{d}_k = -\mathbf{M}_k^{-1} F(\mathbf{x}_k) + \frac{2 \mathbf{x}_k^T \mathbf{M}_k^{-1} F(\mathbf{x}_k)}{1 + 2 \mathbf{x}_k^T \mathbf{M}_k^{-1} \mathbf{x}_k} \mathbf{M}_k^{-1} \mathbf{x}_k. $$

In practice, one computes $\mathbf{y} = \mathbf{M}_k^{-1} (-F(\mathbf{x}_k))$ and $\mathbf{z} = \mathbf{M}_k^{-1} \mathbf{x}_k$ (e.g., via Conjugate Gradient), and then constructs $\mathbf{d}_k$ via the formula above. This avoids dense matrix operations and fully leverages the sparsity of $\mathbf{A}$.

**Final Concrete Iteration Algorithm:**
Given $\mathbf{x}_k$:
1. Compute residual $\mathbf{r}_k = (\mathbf{A} + \|\mathbf{x}_k\|_2^2 \mathbf{I})\mathbf{x}_k - \mathbf{b}$.
2. Solve $\left( \mathbf{A} + \|\mathbf{x}_k\|_2^2 \mathbf{I} \right) \mathbf{z} = \mathbf{x}_k$ and $\left( \mathbf{A} + \|\mathbf{x}_k\|_2^2 \mathbf{I} \right) \mathbf{y} = -\mathbf{r}_k$.
3. Compute scalar $\alpha = \frac{2 \mathbf{x}_k^T \mathbf{y}}{1 + 2 \mathbf{x}_k^T \mathbf{z}}$.
4. Set $\mathbf{x}_{k+1} = \mathbf{x}_k + \mathbf{y} + \alpha \mathbf{z}$.