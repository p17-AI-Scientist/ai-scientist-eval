

```markdown
To show the existence and uniqueness of an upper triangular solution $\mathbf{X}$ to the equation $\mathbf{X}^\top \mathbf{A} \mathbf{X} = \mathbf{S}$, we rely on the properties of symmetric positive definite (s.p.d.) matrices and the uniqueness of the Cholesky decomposition.

**Note on Uniqueness:** The Cholesky decomposition of an s.p.d. matrix is unique if we require the diagonal entries of the triangular factor to be strictly positive. Since equation (5) generalizes the Cholesky factorization, we impose the condition that the diagonal entries of $\mathbf{X}$ must be positive to ensure uniqueness. Without this condition, $\mathbf{X}$ would be unique only up to the signs of its diagonal entries (yielding $2^n$ possible solutions).

### 1. Existence
Since $\mathbf{A}$ is s.p.d., it admits a unique Cholesky decomposition with positive diagonal entries:
$$\mathbf{A} = \mathbf{U}_A^\top \mathbf{U}_A$$
where $\mathbf{U}_A \in \mathbb{R}^{n,n}$ is upper triangular with $u_{A,ii} > 0$ for all $i$.

Similarly, since $\mathbf{S}$ is s.p.d., it admits a unique Cholesky decomposition:
$$\mathbf{S} = \mathbf{U}_S^\top \mathbf{U}_S$$
where $\mathbf{U}_S \in \mathbb{R}^{n,n}$ is upper triangular with $u_{S,ii} > 0$ for all $i$. (Note: $\mathbf{U}_S = \mathbf{L}_S^\top$ where $\mathbf{S} = \mathbf{L}_S \mathbf{L}_S^\top$).

Define the candidate solution:
$$\mathbf{X} = \mathbf{U}_A^{-1} \mathbf{U}_S$$
Since the product and inverse of upper triangular matrices are upper triangular, $\mathbf{X}$ is upper triangular. Furthermore, since $\mathbf{U}_A^{-1}$ and $\mathbf{U}_S$ have positive diagonals, the diagonal entries of $\mathbf{X}$ are positive.

We verify that $\mathbf{X}$ satisfies (5):
$$
\begin{aligned}
\mathbf{X}^\top \mathbf{A} \mathbf{X} &= (\mathbf{U}_A^{-1} \mathbf{U}_S)^\top (\mathbf{U}_A^\top \mathbf{U}_A) (\mathbf{U}_A^{-1} \mathbf{U}_S) \\
&= \mathbf{U}_S^\top (\mathbf{U}_A^{-1})^\top \mathbf{U}_A^\top \mathbf{U}_A \mathbf{U}_A^{-1} \mathbf{U}_S \\
&= \mathbf{U}_S^\top (\mathbf{U}_A^\top)^{-1} \mathbf{U}_A^\top \mathbf{U}_A \mathbf{U}_A^{-1} \mathbf{U}_S \\
&= \mathbf{U}_S^\top \mathbf{I} \cdot \mathbf{I} \cdot \mathbf{U}_S \\
&= \mathbf{U}_S^\top \mathbf{U}_S = \mathbf{S}.
\end{aligned}
$$
Thus, a solution $\mathbf{X}$ exists.

### 2. Uniqueness
Suppose $\mathbf{X}$ is any upper triangular solution to (5) with positive diagonal entries. Substituting $\mathbf{A} = \mathbf{U}_A^\top \mathbf{U}_A$ into (5) gives:
$$\mathbf{X}^\top \mathbf{U}_A^\top \mathbf{U}_A \mathbf{X} = \mathbf{S} \implies (\mathbf{U}_A \mathbf{X})^\top (\mathbf{U}_A \mathbf{X}) = \mathbf{S}$$
Let $\mathbf{Y} = \mathbf{U}_A \mathbf{X}$. Since $\mathbf{U}_A$ and $\mathbf{X}$ are upper triangular, $\mathbf{Y}$ is also upper triangular. The equation becomes:
$$\mathbf{Y}^\top \mathbf{Y} = \mathbf{S} = \mathbf{U}_S^\top \mathbf{U}_S$$
Rearranging this equation by multiplying on the right by $\mathbf{U}_S^{-1}$ and on the left by $\mathbf{U}_S^{-\top}$ yields:
$$\mathbf{U}_S^{-\top} \mathbf{Y}^\top \mathbf{Y} \mathbf{U}_S^{-1} = \mathbf{I} \implies (\mathbf{Y} \mathbf{U}_S^{-1})^\top (\mathbf{Y} \mathbf{U}_S^{-1}) = \mathbf{I}$$
Define $\mathbf{Q} = \mathbf{Y} \mathbf{U}_S^{-1}$. Then $\mathbf{Q}^\top \mathbf{Q} = \mathbf{I}$, so $\mathbf{Q}$ is an orthogonal matrix. 
Moreover, since $\mathbf{Y}$ and $\mathbf{U}_S^{-1}$ are both upper triangular, their product $\mathbf{Q}$ is upper triangular.
An orthogonal matrix that is also upper triangular must be a diagonal matrix with entries $\pm 1$. 
*Proof:* Let $\mathbf{Q}$ be upper triangular. Its columns $\mathbf{q}_j$ have zeros below the diagonal. Orthogonality implies $\|\mathbf{q}_1\| = 1 \implies q_{11} = \pm 1$ and $q_{i1} = 0$ for $i > 1$. For $\mathbf{q}_2$, orthogonality to $\mathbf{q}_1$ and upper triangular structure force $q_{12}=0$ and $q_{i2}=0$ for $i>2$. By induction, $\mathbf{Q}$ is diagonal with $q_{ii} \in \{1, -1\}$.

Thus, $\mathbf{Q} = \text{diag}(q_1, \dots, q_n)$ with $q_i \in \{1, -1\}$.
We have $\mathbf{Y} = \mathbf{Q} \mathbf{U}_S$. Looking at the diagonal entries:
$$y_{ii} = q_i u_{S,ii}$$
Since we require $\mathbf{X}$ to have positive diagonal entries, and $\mathbf{Y} = \mathbf{U}_A \mathbf{X}$ with $\mathbf{U}_A$ having positive diagonals, $\mathbf{Y}$ must also have positive diagonal entries. Given $u_{S,ii} > 0$, this forces $q_i = 1$ for all $i$. Hence, $\mathbf{Q} = \mathbf{I}$.

Consequently, $\mathbf{Y} = \mathbf{U}_S$ and:
$$\mathbf{X} = \mathbf{U}_A^{-1} \mathbf{Y} = \mathbf{U}_A^{-1} \mathbf{U}_S$$
This matches the constructed solution exactly. Therefore, under the condition of positive diagonal entries, the upper triangular solution $\mathbf{X}$ is unique.
```