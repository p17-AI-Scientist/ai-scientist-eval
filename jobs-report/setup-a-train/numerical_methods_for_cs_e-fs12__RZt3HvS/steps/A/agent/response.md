

**Existence**

Since $\mathbf{A}$ and $\mathbf{S}$ are symmetric positive definite (s.p.d.), the Cholesky decomposition theorem guarantees that there exist unique upper triangular matrices $\mathbf{U}_A$ and $\mathbf{U}_S$ with strictly positive diagonal entries such that
$$
\mathbf{A} = \mathbf{U}_A^\top \mathbf{U}_A, \qquad \mathbf{S} = \mathbf{U}_S^\top \mathbf{U}_S.
$$
Define $\mathbf{X} := \mathbf{U}_A^{-1} \mathbf{U}_S$. Because the set of upper triangular matrices is closed under matrix multiplication and inversion (the inverse of an invertible upper triangular matrix is upper triangular), $\mathbf{X}$ is upper triangular.

To verify that $\mathbf{X}$ satisfies equation (5), substitute it into the left-hand side:
\begin{align*}
\mathbf{X}^\top \mathbf{A} \mathbf{X} 
&= (\mathbf{U}_A^{-1} \mathbf{U}_S)^\top (\mathbf{U}_A^\top \mathbf{U}_A) (\mathbf{U}_A^{-1} \mathbf{U}_S) \\
&= \mathbf{U}_S^\top \mathbf{U}_A^{-\top} \mathbf{U}_A^\top \mathbf{U}_A \mathbf{U}_A^{-1} \mathbf{U}_S \\
&= \mathbf{U}_S^\top (\mathbf{U}_A^\top \mathbf{U}_A^{-\top}) (\mathbf{U}_A \mathbf{U}_A^{-1}) \mathbf{U}_S \\
&= \mathbf{U}_S^\top \mathbf{I} \mathbf{I} \mathbf{U}_S \\
&= \mathbf{U}_S^\top \mathbf{U}_S \\
&= \mathbf{S}.
\end{align*}
Thus, an upper triangular solution $\mathbf{X}$ exists.

**Uniqueness**

Suppose $\mathbf{X}_1$ and $\mathbf{X}_2$ are two upper triangular solutions to (5). Then
$$
\mathbf{X}_1^\top \mathbf{A} \mathbf{X}_1 = \mathbf{S} = \mathbf{X}_2^\top \mathbf{A} \mathbf{X}_2.
$$
Substituting $\mathbf{A} = \mathbf{U}_A^\top \mathbf{U}_A$ yields
$$
(\mathbf{U}_A \mathbf{X}_1)^\top (\mathbf{U}_A \mathbf{X}_1) = (\mathbf{U}_A \mathbf{X}_2)^\top (\mathbf{U}_A \mathbf{X}_2).
$$
Let $\mathbf{Y}_1 = \mathbf{U}_A \mathbf{X}_1$ and $\mathbf{Y}_2 = \mathbf{U}_A \mathbf{X}_2$. Since $\mathbf{U}_A$ and both $\mathbf{X}_1, \mathbf{X}_2$ are upper triangular, $\mathbf{Y}_1$ and $\mathbf{Y}_2$ are also upper triangular. The equation simplifies to
$$
\mathbf{Y}_1^\top \mathbf{Y}_1 = \mathbf{Y}_2^\top \mathbf{Y}_2 = \mathbf{S}.
$$
We now show that an upper triangular matrix $\mathbf{Y}$ satisfying $\mathbf{Y}^\top \mathbf{Y} = \mathbf{S}$ is uniquely determined by requiring positive diagonal entries. Consider the diagonal entries of $\mathbf{Y}^\top \mathbf{Y} = \mathbf{S}$. For any $i \in \{1,\dots,n\}$, the $(i,i)$-entry of $\mathbf{Y}^\top \mathbf{Y}$ is
$$
(\mathbf{Y}^\top \mathbf{Y})_{ii} = \sum_{k=1}^n (\mathbf{Y}^\top)_{ik} \mathbf{Y}_{ki} = \sum_{k=1}^i \mathbf{Y}_{ki}^2 = \mathbf{S}_{ii}.
$$
This provides a recursive determination of the diagonal entries of $\mathbf{Y}$:
- For $i=1$: $\mathbf{Y}_{11}^2 = \mathbf{S}_{11} \implies \mathbf{Y}_{11} = \pm \sqrt{\mathbf{S}_{11}}$.
- For $i>1$: $\mathbf{Y}_{ii}^2 = \mathbf{S}_{ii} - \sum_{k=1}^{i-1} \mathbf{Y}_{ki}^2$.

Because $\mathbf{S}$ is s.p.d., all its leading principal submatrices are s.p.d., which implies that the quadratic form on the right-hand side is strictly positive. Hence $\mathbf{Y}_{ii} = \pm \sqrt{\mathbf{S}_{ii} - \sum_{k=1}^{i-1} \mathbf{Y}_{ki}^2}$. 

The standard Cholesky factorization (and the uniqueness theorem associated with the hint) requires selecting the positive square root for each diagonal entry. Under this convention, every diagonal entry of $\mathbf{Y}$ is uniquely fixed. Once the diagonal is fixed, the remaining entries $\mathbf{Y}_{ij}$ ($i < j$) are uniquely determined by the off-diagonal equations $(\mathbf{Y}^\top \mathbf{Y})_{ij} = \mathbf{S}_{ij}$ via forward substitution. Therefore, $\mathbf{Y}_1 = \mathbf{Y}_2 = \mathbf{U}_S$.

Since $\mathbf{U}_A$ is invertible (its diagonal entries are strictly positive), we conclude
$$
\mathbf{X}_1 = \mathbf{U}_A^{-1} \mathbf{Y}_1 = \mathbf{U}_A^{-1} \mathbf{U}_S = \mathbf{X}_2.
$$
Thus, the upper triangular solution $\mathbf{X}$ to (5) is unique.