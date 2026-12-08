

**Solution**

We prove existence and uniqueness by leveraging the properties of the Cholesky decomposition.

**1. Cholesky Decompositions**
Since $\mathbf{S}$ and $\mathbf{A}$ are symmetric positive definite (s.p.d.), they admit unique Cholesky factorizations. By standard convention (and as implied by the hint), we require the diagonal entries of the triangular factors to be strictly positive. Thus, there exist unique upper triangular matrices $\mathbf{U}_S, \mathbf{U}_A \in \mathbb{R}^{n,n}$ with positive diagonals such that:
$$ \mathbf{S} = \mathbf{U}_S^\top \mathbf{U}_S, \qquad \mathbf{A} = \mathbf{U}_A^\top \mathbf{U}_A. $$

**2. Reformulation of the Equation**
Substitute the Cholesky factorization of $\mathbf{A}$ into equation (5):
$$ \mathbf{X}^\top (\mathbf{U}_A^\top \mathbf{U}_A) \mathbf{X} = \mathbf{U}_S^\top \mathbf{U}_S. $$
Using $(\mathbf{U}_A \mathbf{X})^\top = \mathbf{X}^\top \mathbf{U}_A^\top$, this becomes:
$$ (\mathbf{U}_A \mathbf{X})^\top (\mathbf{U}_A \mathbf{X}) = \mathbf{U}_S^\top \mathbf{U}_S. $$
Define $\mathbf{Y} = \mathbf{U}_A \mathbf{X}$. Since $\mathbf{U}_A$ and $\mathbf{X}$ are both upper triangular, their product $\mathbf{Y}$ is also upper triangular. The equation simplifies to:
$$ \mathbf{Y}^\top \mathbf{Y} = \mathbf{U}_S^\top \mathbf{U}_S. \quad (*)$$

**3. Uniqueness Argument**
Taking determinants in $(*)$ gives $\det(\mathbf{Y})^2 = \det(\mathbf{U}_S)^2$. Since $\mathbf{U}_S$ has positive diagonal entries, $\det(\mathbf{U}_S) > 0$, implying $\det(\mathbf{Y}) \neq 0$. Hence, $\mathbf{Y}$ is invertible.
Consider the matrix $\mathbf{Q} = \mathbf{Y} \mathbf{U}_S^{-1}$. Then:
$$ \mathbf{Q}^\top \mathbf{Q} = (\mathbf{U}_S^{-1})^\top \mathbf{Y}^\top \mathbf{Y} \mathbf{U}_S^{-1} = (\mathbf{U}_S^{-1})^\top \mathbf{U}_S^\top \mathbf{U}_S \mathbf{U}_S^{-1} = \mathbf{I}. $$
Thus, $\mathbf{Q}$ is orthogonal. Furthermore, $\mathbf{Q}$ is the product of two upper triangular matrices ($\mathbf{Y}$ and $\mathbf{U}_S^{-1}$), so $\mathbf{Q}$ is upper triangular.
A matrix that is both orthogonal and upper triangular must be diagonal with entries $\pm 1$. (Proof: $\mathbf{Q}^{-1} = \mathbf{Q}^\top$. Upper triangularity of $\mathbf{Q}$ implies lower triangularity of $\mathbf{Q}^\top$; equality forces $\mathbf{Q}$ to be diagonal. Orthogonality then forces diagonal entries to satisfy $q_{ii}^2 = 1$.)
Therefore, $\mathbf{Q} = \mathbf{D}$, where $\mathbf{D} = \operatorname{diag}(\pm 1, \dots, \pm 1)$. 
The uniqueness of the Cholesky decomposition rests on the restriction to positive diagonal entries. Since $\mathbf{U}_A$ and $\mathbf{U}_S$ have positive diagonals, we restrict $\mathbf{X}$ (and thus $\mathbf{Y} = \mathbf{U}_A \mathbf{X}$) to have positive diagonal entries. This requirement forces the diagonal entries of $\mathbf{D} = \mathbf{Y}\mathbf{U}_S^{-1}$ to be $+1$. Consequently, $\mathbf{D} = \mathbf{I}$, yielding $\mathbf{Q} = \mathbf{I}$ and:
$$ \mathbf{Y} = \mathbf{U}_S. $$

**4. Existence and Final Solution**
From $\mathbf{Y} = \mathbf{U}_A \mathbf{X} = \mathbf{U}_S$, we solve for $\mathbf{X}$:
$$ \mathbf{X} = \mathbf{U}_A^{-1} \mathbf{U}_S. $$
Since $\mathbf{U}_A$ is upper triangular and invertible, $\mathbf{U}_A^{-1}$ is upper triangular. The product of upper triangular matrices is upper triangular, so $\mathbf{X}$ satisfies the structural constraint. Direct substitution verifies it solves (5):
$$ (\mathbf{U}_A^{-1} \mathbf{U}_S)^\top \mathbf{A} (\mathbf{U}_A^{-1} \mathbf{U}_S) = \mathbf{U}_S^\top \mathbf{U}_A^{-\top} (\mathbf{U}_A^\top \mathbf{U}_A) \mathbf{U}_A^{-1} \mathbf{U}_S = \mathbf{U}_S^\top \mathbf{U}_S = \mathbf{S}. $$
Thus, a solution exists. Combined with the uniqueness of $\mathbf{Y}$ (and the bijective mapping $\mathbf{X} \mapsto \mathbf{U}_A \mathbf{X}$), the solution $\mathbf{X}$ is unique.

**Conclusion**: Equation (5) has a unique upper triangular solution, explicitly given by $\mathbf{X} = \mathbf{U}_A^{-1} \mathbf{U}_S$, where $\mathbf{U}_A$ and $\mathbf{U}_S$ are the unique Cholesky factors of $\mathbf{A}$ and $\mathbf{S}$ with positive diagonal entries.