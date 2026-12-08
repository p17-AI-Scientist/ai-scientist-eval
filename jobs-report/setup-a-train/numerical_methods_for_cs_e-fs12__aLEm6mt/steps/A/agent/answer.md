Let
\[
F(\mathbf{x},\lambda)=
\begin{bmatrix}
(\mathbf{A}+\lambda \mathbf{I})\mathbf{x}-\mathbf{b}\\[2mm]
\|\mathbf{x}\|_2^2-\lambda
\end{bmatrix}\in\mathbb{R}^{n+1},
\]
so that the nonlinear system (2) is \(F(\mathbf{x},\lambda)=\mathbf{0}\).

The Jacobian of \(F\) is
\[
J_F(\mathbf{x},\lambda)=
\begin{bmatrix}
\mathbf{A}+\lambda \mathbf{I} & \mathbf{x}\\[2mm]
2\mathbf{x}^T & -1
\end{bmatrix}
\in\mathbb{R}^{(n+1)\times(n+1)}.
\]
Indeed, differentiating the first block with respect to \(\mathbf{x}\) gives \(\mathbf{A}+\lambda\mathbf{I}\), and with respect to \(\lambda\) gives \(\mathbf{x}\). Differentiating the second equation with respect to \(\mathbf{x}\) gives \(2\mathbf{x}^T\), and with respect to \(\lambda\) gives \(-1\).

Given the current iterate \((\mathbf{x}^{(k)},\lambda^{(k)})\), Newton's method computes the correction
\[
\begin{bmatrix}
\Delta \mathbf{x}^{(k)}\\[1mm]
\Delta \lambda^{(k)}
\end{bmatrix}
\]
from the linear system
\[
J_F(\mathbf{x}^{(k)},\lambda^{(k)})
\begin{bmatrix}
\Delta \mathbf{x}^{(k)}\\[1mm]
\Delta \lambda^{(k)}
\end{bmatrix}
=
-F(\mathbf{x}^{(k)},\lambda^{(k)}),
\]
that is,
\[
\boxed{
\begin{bmatrix}
\mathbf{A}+\lambda^{(k)}\mathbf{I} & \mathbf{x}^{(k)}\\[2mm]
2(\mathbf{x}^{(k)})^T & -1
\end{bmatrix}
\begin{bmatrix}
\Delta \mathbf{x}^{(k)}\\[1mm]
\Delta \lambda^{(k)}
\end{bmatrix}
=
\begin{bmatrix}
\mathbf{b}-(\mathbf{A}+\lambda^{(k)}\mathbf{I})\mathbf{x}^{(k)}\\[2mm]
\lambda^{(k)}-\|\mathbf{x}^{(k)}\|_2^2
\end{bmatrix}.
}
\]
The next iterate is then
\[
\boxed{
\mathbf{x}^{(k+1)}=\mathbf{x}^{(k)}+\Delta \mathbf{x}^{(k)},
\qquad
\lambda^{(k+1)}=\lambda^{(k)}+\Delta \lambda^{(k)}.
}
\]

Thus the Newton iteration for (2), starting from an initial guess \((\mathbf{x}^{(0)},\lambda^{(0)})\), is:
\[
(\mathbf{A}+\lambda^{(k)}\mathbf{I})\Delta \mathbf{x}^{(k)}
+\mathbf{x}^{(k)}\Delta \lambda^{(k)}
=
\mathbf{b}-(\mathbf{A}+\lambda^{(k)}\mathbf{I})\mathbf{x}^{(k)},
\]
\[
2(\mathbf{x}^{(k)})^T\Delta \mathbf{x}^{(k)}
-\Delta \lambda^{(k)}
=
\lambda^{(k)}-\|\mathbf{x}^{(k)}\|_2^2,
\]
followed by
\[
\mathbf{x}^{(k+1)}=\mathbf{x}^{(k)}+\Delta \mathbf{x}^{(k)},
\qquad
\lambda^{(k+1)}=\lambda^{(k)}+\Delta \lambda^{(k)}.
\]

This is Newton's method applied to the nonlinear system \(F(\mathbf{x},\lambda)=\mathbf{0}\), assuming the Jacobian \(J_F(\mathbf{x}^{(k)},\lambda^{(k)})\) is nonsingular at each iteration.
