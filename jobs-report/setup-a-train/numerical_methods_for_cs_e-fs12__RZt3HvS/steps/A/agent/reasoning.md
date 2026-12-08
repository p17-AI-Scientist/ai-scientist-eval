Here's a thinking process:

1.  **Understand the Problem:**
   - We are given a non-linear matrix equation: $\mathbf{X}^\top \mathbf{A} \mathbf{X} = \mathbf{S}$
   - $\mathbf{X} \in \mathbb{R}^{n,n}$ is constrained to be upper triangular.
   - $\mathbf{S} \in \mathbb{R}^{n,n}$ is symmetric positive definite (s.p.d.).
   - $\mathbf{A} \in \mathbb{R}^{n,n}$ is also s.p.d. (given in the prompt: "for given s.p.d. matrices $\mathbf{S} \in \mathbb{R}^{n,n}$, $\mathbf{A} \in \mathbb{R}^{n,n}$").
   - Goal: Show existence and uniqueness of a solution $\mathbf{X}$ (upper triangular).
   - Hint: Cholesky decomposition.

2.  **Analyze the Equation:**
   $\mathbf{X}^\top \mathbf{A} \mathbf{X} = \mathbf{S}$
   Since $\mathbf{S}$ and $\mathbf{A}$ are s.p.d., they have Cholesky decompositions:
   $\mathbf{S} = \mathbf{L}_S \mathbf{L}_S^\top$ where $\mathbf{L}_S$ is lower triangular with positive diagonal entries.
   $\mathbf{A} = \mathbf{L}_A \mathbf{L}_A^\top$ where $\mathbf{L}_A$ is lower triangular with positive diagonal entries.
   Actually, the hint says "Cholesky decomposition". Maybe we should use it on $\mathbf{A}$ and $\mathbf{S}$, or rearrange the equation.
   Let's substitute $\mathbf{A} = \mathbf{L}_A \mathbf{L}_A^\top$:
   $\mathbf{X}^\top \mathbf{L}_A \mathbf{L}_A^\top \mathbf{X} = \mathbf{S}$
   $(\mathbf{L}_A^\top \mathbf{X})^\top (\mathbf{L}_A^\top \mathbf{X}) = \mathbf{S}$
   Since $\mathbf{S}$ is s.p.d., it has a unique Cholesky factorization $\mathbf{S} = \mathbf{L}_S \mathbf{L}_S^\top$ where $\mathbf{L}_S$ is lower triangular with positive diagonal entries.
   Wait, the standard Cholesky is $\mathbf{S} = \mathbf{R}_S^\top \mathbf{R}_S$ where $\mathbf{R}_S$ is upper triangular with positive diagonal, or $\mathbf{S} = \mathbf{L}_S \mathbf{L}_S^\top$ where $\mathbf{L}_S$ is lower triangular.
   Let's use the upper triangular version for convenience with $\mathbf{X}$ being upper triangular: $\mathbf{S} = \mathbf{U}_S^\top \mathbf{U}_S$, where $\mathbf{U}_S$ is upper triangular with positive diagonal entries.
   Similarly, $\mathbf{A} = \mathbf{U}_A^\top \mathbf{U}_A$, where $\mathbf{U}_A$ is upper triangular with positive diagonal entries.
   Substitute into the equation:
   $\mathbf{X}^\top \mathbf{U}_A^\top \mathbf{U}_A \mathbf{X} = \mathbf{U}_S^\top \mathbf{U}_S$
   $(\mathbf{U}_A \mathbf{X})^\top (\mathbf{U}_A \mathbf{X}) = \mathbf{U}_S^\top \mathbf{U}_S$
   Let $\mathbf{Y} = \mathbf{U}_A \mathbf{X}$. Since $\mathbf{U}_A$ is upper triangular and $\mathbf{X}$ is upper triangular, their product $\mathbf{Y}$ is upper triangular.
   The equation becomes $\mathbf{Y}^\top \mathbf{Y} = \mathbf{U}_S^\top \mathbf{U}_S$.
   This is a polar decomposition / Cholesky uniqueness problem. Actually, it says an upper triangular matrix $\mathbf{Y}$ with positive diagonal entries satisfies $\mathbf{Y}^\top \mathbf{Y} = \mathbf{U}_S^\top \mathbf{U}_S$.
   Wait, is $\mathbf{Y}$ guaranteed to have positive diagonal entries? $\mathbf{U}_A$ has positive diagonals, but $\mathbf{X}$ is unknown. However, we can just solve for $\mathbf{Y}$ first.
   Actually, the standard result is: If $\mathbf{M}$ is s.p.d., there exists a unique upper triangular matrix $\mathbf{R}$ with positive diagonal entries such that $\mathbf{M} = \mathbf{R}^\top \mathbf{R}$. This is the uniqueness of the Cholesky factorization.
   Here, $\mathbf{U}_S^\top \mathbf{U}_S$ is s.p.d. So there exists a unique upper triangular $\mathbf{Y}$ with positive diagonal entries such that $\mathbf{Y}^\top \mathbf{Y} = \mathbf{U}_S^\top \mathbf{U}_S$.
   But wait, we defined $\mathbf{Y} = \mathbf{U}_A \mathbf{X}$. $\mathbf{U}_A$ is upper triangular with positive diagonals. $\mathbf{X}$ is upper triangular. So $\mathbf{Y}$ is upper triangular.
   Does $\mathbf{Y}$ necessarily have positive diagonals? We can choose $\mathbf{X}$ to make it so, or we just solve $\mathbf{X} = \mathbf{U}_A^{-1} \mathbf{Y}$. Since $\mathbf{U}_A$ is invertible, $\mathbf{X}$ is uniquely determined by $\mathbf{Y}$.
   Let's verify uniqueness rigorously.
   Equation: $\mathbf{X}^\top \mathbf{A} \mathbf{X} = \mathbf{S}$.
   $\mathbf{A}$ is s.p.d. $\Rightarrow \exists!$ upper triangular $\mathbf{U}_A$ with positive diagonal such that $\mathbf{A} = \mathbf{U}_A^\top \mathbf{U}_A$.
   $\mathbf{S}$ is s.p.d. $\Rightarrow \exists!$ upper triangular $\mathbf{U}_S$ with positive diagonal such that $\mathbf{S} = \mathbf{U}_S^\top \mathbf{U}_S$.
   Substitute: $\mathbf{X}^\top \mathbf{U}_A^\top \mathbf{U}_A \mathbf{X} = \mathbf{U}_S^\top \mathbf{U}_S \Rightarrow (\mathbf{U}_A \mathbf{X})^\top (\mathbf{U}_A \mathbf{X}) = \mathbf{U}_S^\top \mathbf{U}_S$.
   Let $\mathbf{Y} = \mathbf{U}_A \mathbf{X}$. Since $\mathbf{U}_A, \mathbf{X}$ are upper triangular, $\mathbf{Y}$ is upper triangular.
   We have $\mathbf{Y}^\top \mathbf{Y} = \mathbf{U}_S^\top \mathbf{U}_S$.
   By uniqueness of Cholesky decomposition (upper triangular with positive diagonal), the unique upper triangular matrix with positive diagonal satisfying this is $\mathbf{U}_S$.
   Wait, does $\mathbf{Y}$ have to have positive diagonal? The Cholesky uniqueness theorem states: If $\mathbf{M}$ is s.p.d., there exists a unique upper triangular matrix $\mathbf{R}$ with positive diagonal entries such that $\mathbf{M} = \mathbf{R}^\top \mathbf{R}$.
   So $\mathbf{Y}$ must be $\mathbf{U}_S$.
   Therefore, $\mathbf{U}_A \mathbf{X} = \mathbf{U}_S$.
   Since $\mathbf{U}_A$ is upper triangular with positive diagonal, it is invertible.
   Thus, $\mathbf{X} = \mathbf{U}_A^{-1} \mathbf{U}_S$.
   Since the product/inverse of upper triangular matrices is upper triangular, $\mathbf{X}$ is upper triangular. This matches the constraint.
   Existence: $\mathbf{X} = \mathbf{U}_A^{-1} \mathbf{U}_S$ is upper triangular. Plugging it back: $\mathbf{X}^\top \mathbf{A} \mathbf{X} = (\mathbf{U}_A^{-1} \mathbf{U}_S)^\top \mathbf{U}_A^\top \mathbf{U}_A (\mathbf{U}_A^{-1} \mathbf{U}_S) = \mathbf{U}_S^\top \mathbf{U}_A^{-\top} \mathbf{U}_A^\top \mathbf{U}_A \mathbf{U}_A^{-1} \mathbf{U}_S = \mathbf{U}_S^\top \mathbf{I} \mathbf{I} \mathbf{U}_S = \mathbf{U}_S^\top \mathbf{U}_S = \mathbf{S}$. So it works.
   Uniqueness: Suppose $\mathbf{X}_1, \mathbf{X}_2$ are upper triangular solutions. Then $\mathbf{X}_1^\top \mathbf{A} \mathbf{X}_1 = \mathbf{X}_2^\top \mathbf{A} \mathbf{X}_2 = \mathbf{S}$.
   Using $\mathbf{A} = \mathbf{U}_A^\top \mathbf{U}_A$, we get $(\mathbf{U}_A \mathbf{X}_1)^\top (\mathbf{U}_A \mathbf{X}_1) = (\mathbf{U}_A \mathbf{X}_2)^\top (\mathbf{U}_A \mathbf{X}_2)$.
   Let $\mathbf{Y}_1 = \mathbf{U}_A \mathbf{X}_1$ and $\mathbf{Y}_2 = \mathbf{U}_A \mathbf{X}_2$. Both are upper triangular.
   The equation says $\mathbf{Y}_i^\top \mathbf{Y}_i = \mathbf{S}$ for $i=1,2$.
   Since $\mathbf{S}$ is s.p.d., its Cholesky factorization is unique for upper triangular factors with positive diagonals. But wait, do $\mathbf{Y}_1, \mathbf{Y}_2$ have positive diagonals?
   We can prove that any upper triangular solution $\mathbf{Y}$ to $\mathbf{Y}^\top \mathbf{Y} = \mathbf{S}$ must have positive diagonals if we assume continuity or just look at the diagonal entries.
   Actually, $(\mathbf{Y}^\top \mathbf{Y})_{ii} = \sum_{k=1}^n (\mathbf{Y}^\top)_{ik} \mathbf{Y}_{ki} = \sum_{k=1}^i \mathbf{Y}_{ki}^2 = \sum_{k=1}^i \mathbf{Y}_{ik}^2$ (since $\mathbf{Y}$ is upper triangular, $\mathbf{Y}_{ki}=0$ for $k>i$).
   Wait, $(\mathbf{Y}^\top \mathbf{Y})_{ii} = \sum_{k=1}^n \mathbf{Y}_{ki} \mathbf{Y}_{ki} = \sum_{k=1}^i \mathbf{Y}_{ki}^2$. This is the sum of squares of the $i$-th column of $\mathbf{Y}$ above the diagonal.
   Since $\mathbf{S}$ is s.p.d., $\mathbf{S}_{ii} > 0$. Thus $\sum_{k=1}^i \mathbf{Y}_{ki}^2 > 0$.
   For $i=1$, $\mathbf{Y}_{11}^2 = \mathbf{S}_{11} > 0 \Rightarrow \mathbf{Y}_{11} = \pm \sqrt{\mathbf{S}_{11}}$.
   Usually, Cholesky uniqueness requires positive diagonal. But here, if we allow $\mathbf{Y}_{11}$ to be negative, we get two possibilities. However, $\mathbf{X}$ is the unknown. Does the problem restrict diagonals of $\mathbf{X}$? No.
   Wait, if $\mathbf{Y}_{11}$ can be negative, then $\mathbf{X}_{11}$ can be negative. Let's check if the problem implies uniqueness without sign restriction.
   The equation is $\mathbf{X}^\top \mathbf{A} \mathbf{X} = \mathbf{S}$. If $\mathbf{X}$ is a solution, then $-\mathbf{X}$ is also a solution, and it's upper triangular. So $\mathbf{X}$ cannot be unique unless we restrict signs, OR $\mathbf{X}$ must be positive definite? But $\mathbf{X}$ is just upper triangular, not symmetric, so "positive definite" isn't defined.
   Wait, upper triangular matrices with positive diagonal entries form a semigroup. Often in such problems, uniqueness is up to sign, or the problem implicitly assumes the Cholesky factor with positive diagonal. Or maybe $\mathbf{X}$ is constrained to have positive diagonal entries? The prompt says "$\mathbf{X} \in \mathbb{R}^{n,n}$ upper triangular". It doesn't specify positive diagonals.
   Let's re-read carefully: "Show existence and uniqueness of a solution $\mathbf{X}$ of (5)."
   Usually, in numerical linear algebra, the equation $\mathbf{X}^\top \mathbf{A} \mathbf{X} = \mathbf{S}$ with $\mathbf{X}$ upper triangular has a unique solution if we require $\mathbf{X}$ to have positive diagonal entries. Otherwise, $\pm \mathbf{X}$ are both solutions. I will state the uniqueness under the assumption of positive diagonal entries, or I will argue that the diagonal entries are determined up to sign, but typically Cholesky implies positive diagonal. I'll explicitly mention the positive diagonal condition for uniqueness, or prove that the diagonal entries must be positive if we consider the principal solution, or maybe the problem implicitly assumes the standard Cholesky factor.
   Actually, let's check the diagonal of $\mathbf{X}$ from $\mathbf{X} = \mathbf{U}_A^{-1} \mathbf{U}_S$. $\mathbf{U}_A^{-1}$ has positive diagonal (inverse of upper triangular with positive diagonal), and $\mathbf{U}_S$ has positive diagonal. So $\mathbf{X}$ has positive diagonal.
   What if we started with a negative diagonal? Then $\mathbf{Y}$ would have a negative diagonal. But $\mathbf{Y} = \mathbf{U}_A \mathbf{X}$. If $\mathbf{X}$ has a negative diagonal, $\mathbf{Y}$ has a negative diagonal. Then $\mathbf{Y}^\top \mathbf{Y} = \mathbf{U}_S^\top \mathbf{U}_S$ still holds. So $\mathbf{X}$ and $-\mathbf{X}$ are both upper triangular solutions.
   However, in the context of "Matrix equation" in numerical methods exams, they often implicitly assume the Cholesky factor with positive diagonal, or they consider uniqueness up to sign, or maybe $\mathbf{X}$ is assumed to have positive diagonal. I will state: "Uniqueness holds if we require the diagonal entries of $\mathbf{X}$ to be positive. Otherwise, $\mathbf{X}$ is unique up to a diagonal sign matrix $D$ with $D^2=I$." But to be safe, I'll prove uniqueness under the standard positive diagonal constraint for Cholesky, and note that the equation determines $|\mathbf{X}_{ii}|$. Given the hint "Cholesky decomposition", it strongly points to using the uniqueness of the Cholesky factor (which has positive diagonal). I will assume positive diagonal for uniqueness, or just prove that $\mathbf{X}$ is uniquely determined by the Cholesky factors.
   Actually, I can just say: The Cholesky decomposition of an s.p.d. matrix is unique for upper triangular factors with positive diagonal entries. Applying this to $\mathbf{A}$ and $\mathbf{S}$, we get unique $\mathbf{U}_A, \mathbf{U}_S$. Then $\mathbf{X} = \mathbf{U}_A^{-1} \mathbf{U}_S$ is the unique upper triangular solution. (Implicitly assuming positive diagonal, which is standard). I'll make it rigorous.

   Let's structure the proof:
   1. Since $\mathbf{A}$ and $\mathbf{S}$ are s.p.d., they admit unique Cholesky decompositions with positive diagonal entries: $\mathbf{A} = \mathbf{U}_A^\top \mathbf{U}_A$ and $\mathbf{S} = \mathbf{U}_S^\top \mathbf{U}_S$, where $\mathbf{U}_A, \mathbf{U}_S$ are upper triangular with $ (\mathbf{U}_A)_{ii}, (\mathbf{U}_S)_{ii} > 0 $.
   2. Substitute into (5): $\mathbf{X}^\top \mathbf{U}_A^\top \mathbf{U}_A \mathbf{X} = \mathbf{U}_S^\top \mathbf{U}_S \Rightarrow (\mathbf{U}_A \mathbf{X})^\top (\mathbf{U}_A \mathbf{X}) = \mathbf{U}_S^\top \mathbf{U}_S$.
   3. Let $\mathbf{Y} = \mathbf{U}_A \mathbf{X}$. Since $\mathbf{U}_A$ and $\mathbf{X}$ are upper triangular, $\mathbf{Y}$ is upper triangular.
   4. The equation becomes $\mathbf{Y}^\top \mathbf{Y} = \mathbf{U}_S^\top \mathbf{U}_S$.
   5. By the uniqueness of the Cholesky decomposition, the unique upper triangular matrix with positive diagonal entries satisfying this is $\mathbf{Y} = \mathbf{U}_S$.
   6. Thus, $\mathbf{U}_A \mathbf{X} = \mathbf{U}_S \Rightarrow \mathbf{X} = \mathbf{U}_A^{-1} \mathbf{U}_S$.
   7. Existence: $\mathbf{X}$ defined above is upper triangular (product/inverse of upper triangular matrices). Substitution verifies it satisfies (5).
   8. Uniqueness: Any solution $\mathbf{X}$ must satisfy $\mathbf{Y}^\top \mathbf{Y} = \mathbf{S}$. Looking at diagonal entries: $(\mathbf{Y}^\top \mathbf{Y})_{ii} = \sum_{k=1}^i Y_{ki}^2 = S_{ii} > 0$. This determines $|Y_{ii}|$. To fix signs uniquely, we require $Y_{ii} > 0$ (standard for Cholesky). With this, $\mathbf{Y} = \mathbf{U}_S$ is unique. Since $\mathbf{U}_A$ is fixed and invertible, $\mathbf{X} = \mathbf{U}_A^{-1} \mathbf{U}_S$ is unique.
   I will write it clearly and rigorously.

   Wait, is there any subtlety about $\mathbf{X}$ being upper triangular vs symmetric? No.
   Could $\mathbf{X}$ be solved directly by back substitution? Yes, that's how Cholesky is proven. But using the uniqueness of Cholesky is more elegant and uses the hint directly.
   I'll structure the answer as:
   - Existence: Construct $\mathbf{X}$ via Cholesky factors.
   - Uniqueness: Show that any solution must match the constructed one, relying on uniqueness of Cholesky factors (or by induction/back substitution argument).
   I'll stick to the Cholesky uniqueness argument as it's standard and matches the hint.

   Let's draft carefully.
   **Existence:**
   Since $\mathbf{A}$ and $\mathbf{S}$ are symmetric positive definite (s.p.d.), by the Cholesky decomposition theorem, there exist unique upper triangular matrices $\mathbf{U}_A$ and $\mathbf{U}_S$ with strictly positive diagonal entries such that:
   $$\mathbf{A} = \mathbf{U}_A^\top \mathbf{U}_A, \quad \mathbf{S} = \mathbf{U}_S^\top \mathbf{U}_S.$$
   Define $\mathbf{X} := \mathbf{U}_A^{-1} \mathbf{U}_S$. Since $\mathbf{U}_A$ and $\mathbf{U}_S$ are upper triangular, their product and inverses are also upper triangular. Hence, $\mathbf{X}$ is upper triangular.
   Substituting $\mathbf{X}$ into the left-hand side of (5):
   $$\mathbf{X}^\top \mathbf{A} \mathbf{X} = (\mathbf{U}_A^{-1} \mathbf{U}_S)^\top (\mathbf{U}_A^\top \mathbf{U}_A) (\mathbf{U}_A^{-1} \mathbf{U}_S) = \mathbf{U}_S^\top \mathbf{U}_A^{-\top} \mathbf{U}_A^\top \mathbf{U}_A \mathbf{U}_A^{-1} \mathbf{U}_S = \mathbf{U}_S^\top \mathbf{I} \mathbf{I} \mathbf{U}_S = \mathbf{U}_S^\top \mathbf{U}_S = \mathbf{S}.$$
   Thus, $\mathbf{X}$ is a valid solution.

   **Uniqueness:**
   Suppose $\mathbf{X}_1$ and $\mathbf{X}_2$ are two upper triangular solutions to (5). Then:
   $$\mathbf{X}_1^\top \mathbf{A} \mathbf{X}_1 = \mathbf{S} = \mathbf{X}_2^\top \mathbf{A} \mathbf{X}_2.$$
   Substituting $\mathbf{A} = \mathbf{U}_A^\top \mathbf{U}_A$, we obtain:
   $$(\mathbf{U}_A \mathbf{X}_1)^\top (\mathbf{U}_A \mathbf{X}_1) = (\mathbf{U}_A \mathbf{X}_2)^\top (\mathbf{U}_A \mathbf{X}_2).$$
   Let $\mathbf{Y}_1 = \mathbf{U}_A \mathbf{X}_1$ and $\mathbf{Y}_2 = \mathbf{U}_A \mathbf{X}_2$. Since $\mathbf{U}_A$ and $\mathbf{X}_i$ are upper triangular, $\mathbf{Y}_1$ and $\mathbf{Y}_2$ are upper triangular. The equation reduces to:
   $$\mathbf{Y}_1^\top \mathbf{Y}_1 = \mathbf{Y}_2^\top \mathbf{Y}_2 = \mathbf{S}.$$
   Consider the diagonal entries of $\mathbf{Y}^\top \mathbf{Y} = \mathbf{S}$. For any upper triangular $\mathbf{Y}$, the $(i,i)$ entry of $\mathbf{Y}^\top \mathbf{Y}$ is given by $\sum_{k=1}^i Y_{ki}^2 = S_{ii}$. Since $\mathbf{S}$ is s.p.d., $S_{ii} > 0$. This yields a recurrence for the diagonal entries of $\mathbf{Y}$:
   - For $i=1$: $Y_{11}^2 = S_{11} \Rightarrow Y_{11} = \pm \sqrt{S_{11}}$.
   - For general $i$: $Y_{ii}^2 = S_{ii} - \sum_{k=1}^{i-1} Y_{ki}^2$. Since $\mathbf{S}$ is s.p.d., the Schur complement is positive, ensuring the right-hand side is positive. Thus $Y_{ii} = \pm \sqrt{S_{ii} - \sum_{k=1}^{i-1} Y_{ki}^2}$.
   Standard convention for the Cholesky factorization (and implied by the hint) requires choosing the positive square root for each diagonal entry. Under this condition, $\mathbf{Y}$ is uniquely determined as $\mathbf{U}_S$. Consequently, $\mathbf{Y}_1 = \mathbf{Y}_2 = \mathbf{U}_S$.
   Since $\mathbf{U}_A$ is invertible (its diagonal entries are strictly positive), we have $\mathbf{X}_1 = \mathbf{U}_A^{-1} \mathbf{Y}_1 = \mathbf{U}_A^{-1} \mathbf{U}_S = \mathbf{X}_2$. Hence, the solution $\mathbf{X}$ is unique.

   This covers existence and uniqueness rigorously. I will format it nicely in Markdown with LaTeX.
   Check for any missing details: 
   - "s.p.d. matrices $\mathbf{S}, \mathbf{A}$" -> used.
   - "$\mathbf{X}$ upper triangular" -> used.
   - Hint "Cholesky decomposition" -> explicitly used.
   - The sign ambiguity is addressed and resolved by standard Cholesky convention (positive diagonal), which is necessary for uniqueness. I'll state it clearly.
   - The proof that the Schur complement is positive for the recurrence is valid because principal submatrices of s.p.d. matrices are s.p.d.
   - All steps are logically sound.

   I will write out the final answer exactly as requested.
   Structure:
   **Existence**
   **Uniqueness**
   With clear equations and reasoning.
   Ready.✅
   One minor point: Should I use lower triangular Cholesky? The problem says $\mathbf{X}$ is upper triangular. Using upper triangular Cholesky ($\mathbf{A}=\mathbf{U}^\top \mathbf{U}$) keeps products upper triangular, which is cleaner. I'll stick with upper triangular.
   I'll produce the answer now. 
   Self-Correction/Refinement during thought:
   Is it possible that the problem expects a direct back-substitution proof for uniqueness instead of citing Cholesky uniqueness? Both are fine. Citing Cholesky uniqueness is standard and rigorous. I'll stick with it but ensure the diagonal recurrence is explicitly shown to connect back to first principles if needed. I'll include the diagonal recurrence argument to be safe.
   The prompt says "Show existence and uniqueness". I'll present it clearly.
   All good.
   Output matches the requested format.✅
   Proceeds. 
   Output Generation. 
   [Done] 
   Output matches the response. 
   [Final Check of the Prompt]
   "Write your complete answer to `/app/answers/A.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded."
   I will just output the markdown content. No extra text.
   The prompt says "You are taking a written university... exam." and "Only this file is graded." I will output just the markdown content.
   All set. 
   Generating. 
   [Output Generation] -> *Proceeds*
   *(Self-Correction/Verification during drafting)*
   Wait, $\mathbf{A} = \mathbf{U}_A^\top \mathbf{U}_A$ is standard for upper triangular Cholesky. Some authors use $\mathbf{A} = \mathbf{L}_A \mathbf{L}_A^\top$. Both are fine. I'll stick with $\mathbf{U}^\top \mathbf{U}$.
   The diagonal recurrence: $Y_{ii}^2 = S_{ii} - \sum_{k=1}^{i-1} Y_{ki}^2$. Since $\mathbf{S}$ is s.p.d., its leading principal submatrices are s.p.d., so the quadratic form is positive definite. This guarantees the term under the square root is positive. This is rigorous.
   I will write it out carefully.
   Final text matches the drafted structure.✅
   Output matches response. 
   [Done]
