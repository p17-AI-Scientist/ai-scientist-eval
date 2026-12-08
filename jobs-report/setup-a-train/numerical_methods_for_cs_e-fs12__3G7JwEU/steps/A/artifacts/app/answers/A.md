Let
\[
F(\mathbf{x},\lambda)=
\begin{pmatrix}
(\mathbf{A}+\lambda \mathbf{I})\mathbf{x}-\mathbf{b}\\
\|\mathbf{x}\|_2^2-\lambda
\end{pmatrix}.
\]
Then the nonlinear system (2) is \(F(\mathbf{x},\lambda)=\mathbf{0}\). Its Jacobian is
\[
J_F(\mathbf{x},\lambda)=
\begin{pmatrix}
\mathbf{A}+\lambda \mathbf{I} & \mathbf{x}\\
2\mathbf{x}^T & -1
\end{pmatrix}.
\]
Given an initial approximation \((\mathbf{x}^{(0)},\lambda^{(0)})\), Newton's method computes for \(k=0,1,2,\dots\) the corrections
\((\Delta \mathbf{x}^{(k)},\Delta \lambda^{(k)})\) from
\[
\begin{pmatrix}
\mathbf{A}+\lambda^{(k)}\mathbf{I} & \mathbf{x}^{(k)}\\[2mm]
2(\mathbf{x}^{(k)})^T & -1
\end{pmatrix}
\begin{pmatrix}
\Delta \mathbf{x}^{(k)}\\[1mm]
\Delta \lambda^{(k)}
\end{pmatrix}
=
-
\begin{pmatrix}
(\mathbf{A}+\lambda^{(k)}\mathbf{I})\mathbf{x}^{(k)}-\mathbf{b}\\[2mm]
\|\mathbf{x}^{(k)}\|_2^2-\lambda^{(k)}
\end{pmatrix},
\]
and updates
\[
\mathbf{x}^{(k+1)}=\mathbf{x}^{(k)}+\Delta \mathbf{x}^{(k)},\qquad
\lambda^{(k+1)}=\lambda^{(k)}+\Delta \lambda^{(k)}.
\]
Equivalently,
\[
\begin{aligned}
(\mathbf{A}+\lambda^{(k)}\mathbf{I})\Delta \mathbf{x}^{(k)}
+\mathbf{x}^{(k)}\Delta \lambda^{(k)}
&=
-\bigl((\mathbf{A}+\lambda^{(k)}\mathbf{I})\mathbf{x}^{(k)}-\mathbf{b}\bigr),\\
2(\mathbf{x}^{(k)})^T\Delta \mathbf{x}^{(k)}
-\Delta \lambda^{(k)}
&=
-\bigl(\|\mathbf{x}^{(k)}\|_2^2-\lambda^{(k)}\bigr).
\end{aligned}
\]
This linear system is solved at each Newton step for the correction, and the iterate is updated as above.
