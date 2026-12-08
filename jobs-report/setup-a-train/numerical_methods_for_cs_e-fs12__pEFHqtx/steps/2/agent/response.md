

**Answer to Question 2**

Let $\mathcal{S}_{3, \mathcal{M}}$ denote the vector space of cubic splines on the knot set $\mathcal{M} = \{t_0, \dots, t_n\}$:
$$
\mathcal{S}_{3, \mathcal{M}} := \left\{ s \in C^2[a,b] \;\middle|\; s|_{[t_i, t_{i+1}]} \in \mathbb{P}_3, \; i = 0, \dots, n-1 \right\}.
$$
The dimension of $\mathcal{S}_{3, \mathcal{M}}$ is $n+3$. Standard theory guarantees that a cubic spline interpolant defined by $n+1$ point constraints and two additional boundary constraints is unique, provided the boundary conditions are of the appropriate type (e.g., derivative or second-derivative values at the endpoints).

\subsection*{1. Complete Cubic Spline Interpolant}
The complete (or clamped) cubic spline interpolant $s \in \mathcal{S}_{3, \mathcal{M}}$ of a function $f$ is the unique element satisfying
\begin{align}
s(t_i) &= f(t_i), \quad i = 0, \dots, n, \label{eq:point} \\
s'(a) &= f'(a), \nonumber \\
s'(b) &= f'(b). \nonumber
\end{align}
Let $p$ be a cubic polynomial on $[a,b]$. Since every cubic polynomial is trivially a piecewise cubic polynomial on any partition, $p \in \mathbb{P}_3 \subset \mathcal{S}_{3, \mathcal{M}}$. Moreover, $p \in C^\infty[a,b]$, so the $C^2$ continuity conditions across interior knots $t_1, \dots, t_{n-1}$ are automatically satisfied.

By construction, $p$ satisfies the point interpolation conditions $p(t_i) = p(t_i)$ for all $i=0,\dots,n$, and the endpoint derivative conditions $p'(a) = p'(a)$ and $p'(b) = p'(b)$. Because the complete cubic spline interpolation problem imposes exactly $n+3$ linearly independent constraints on an $(n+3)$-dimensional space, the solution is unique. Since $p$ satisfies all defining conditions, it must be that
$$
s_{\text{complete}} \equiv p \quad \text{on } [a,b].
$$

\subsection*{2. Natural Cubic Spline Interpolant}
The natural cubic spline interpolant $s_N \in \mathcal{S}_{3, \mathcal{M}}$ is the unique element satisfying the interpolation conditions \eqref{eq:point} together with the natural boundary conditions
$$
s_N''(a) = 0, \quad s_N''(b) = 0.
$$
For $s_N$ to agree with $p$, it is necessary that $p$ itself satisfies these boundary conditions. That is, we would require
$$
p''(a) = 0 \quad \text{and} \quad p''(b) = 0.
$$
Write $p(x) = c_3 x^3 + c_2 x^2 + c_1 x + c_0$. Its second derivative is $p''(x) = 6c_3 x + 2c_2$, a linear function. Evaluating at the endpoints yields the linear system
$$
\begin{pmatrix} a & 1 \\ b & 1 \end{pmatrix} \begin{pmatrix} 6c_3 \\ 2c_2 \end{pmatrix} = \begin{pmatrix} 0 \\ 0 \end{pmatrix}.
$$
Since $a < b$, the matrix is invertible, implying $6c_3 = 0$ and $2c_2 = 0$, so $c_3 = c_2 = 0$. This forces $p$ to be at most linear. Consequently, for any genuine cubic polynomial ($c_3 \neq 0$), $p''(a)$ and $p''(b)$ cannot both vanish.

Because $p$ fails to satisfy the natural boundary conditions, it does not belong to the affine subspace of splines constrained by $s_N''(a)=s_N''(b)=0$. By uniqueness of the natural cubic spline interpolant, we conclude that
$$
s_N \not\equiv p \quad \text{in general.}
$$

\textbf{Concrete Counterexample:} Take $p(x) = x^3$ on $[a,b] = [0,1]$ with $\mathcal{M} = \{0, 1\}$. Then $p''(0) = 0$ but $p''(1) = 6 \neq 0$. The natural cubic spline must satisfy $s_N''(1) = 0$, whereas $p''(1) = 6$. Hence $s_N \neq p$.

\subsection*{Conclusion}
The complete cubic spline interpolant recovers any cubic polynomial exactly because the polynomial lies in the spline space and inherently satisfies the clamped derivative boundary conditions, matching the unique interpolant. The natural cubic spline, however, enforces zero second derivatives at the endpoints, which a general cubic polynomial does not satisfy; thus, the natural interpolant generally deviates from $p$.