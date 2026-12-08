Let
\[
z_k=\begin{pmatrix}x_k\\ \lambda_k\end{pmatrix}\in \mathbb R^{n+1},
\qquad 
F(z)=
\begin{pmatrix}
(\mathbf A+\lambda \mathbf I)\mathbf x-\mathbf b\\[2mm]
\|\mathbf x\|_2^2-\lambda
\end{pmatrix}.
\]
The nonlinear system (2) is \(F(z)=0\). Its Jacobian is
\[
J_F(z)=
\begin{pmatrix}
\mathbf A+\lambda \mathbf I & \mathbf x\\[2mm]
2\mathbf x^T & -1
\end{pmatrix}.
\]
Indeed, differentiating the first block gives
\[
\partial_{\mathbf x}\big((\mathbf A+\lambda \mathbf I)\mathbf x-\mathbf b\big)
= \mathbf A+\lambda \mathbf I,
\qquad
\partial_\lambda\big((\mathbf A+\lambda \mathbf I)\mathbf x-\mathbf b\big)
=\mathbf x,
\]
and differentiating the second equation gives
\[
\partial_{\mathbf x}\big(\|\mathbf x\|_2^2-\lambda\big)=2\mathbf x^T,
\qquad
\partial_\lambda\big(\|\mathbf x\|_2^2-\lambda\big)=-1.
\]

The Newton iteration consists of solving, at the current iterate \((\mathbf x_k,\lambda_k)\),
\[
J_F(\mathbf x_k,\lambda_k)
\begin{pmatrix}\Delta \mathbf x_k\\ \Delta \lambda_k\end{pmatrix}
=
-F(\mathbf x_k,\lambda_k),
\]
and then updating
\[
\mathbf x_{k+1}=\mathbf x_k+\Delta \mathbf x_k,
\qquad
\lambda_{k+1}=\lambda_k+\Delta \lambda_k.
\]
Explicitly, the linear system for the Newton step is
\[
\boxed{
\begin{cases}
(\mathbf A+\lambda_k \mathbf I)\Delta \mathbf x_k
+\Delta \lambda_k\,\mathbf x_k
=
\mathbf b-(\mathbf A+\lambda_k \mathbf I)\mathbf x_k,\\[2mm]
2\mathbf x_k^T\Delta \mathbf x_k-\Delta \lambda_k
=
\lambda_k-\|\mathbf x_k\|_2^2,
\end{cases}}
\]
followed by
\[
\boxed{
\mathbf x_{k+1}=\mathbf x_k+\Delta \mathbf x_k,
\qquad
\lambda_{k+1}=\lambda_k+\Delta \lambda_k.
}
\]
Equivalently, using the Jacobian,
\[
\boxed{
\begin{pmatrix}
\mathbf A+\lambda_k \mathbf I & \mathbf x_k\\[1mm]
2\mathbf x_k^T & -1
\end{pmatrix}
\begin{pmatrix}
\Delta \mathbf x_k\\ \Delta \lambda_k
\end{pmatrix}
=
\begin{pmatrix}
\mathbf b-(\mathbf A+\lambda_k \mathbf I)\mathbf x_k\\[1mm]
\lambda_k-\|\mathbf x_k\|_2^2
\end{pmatrix}.
}
\]
Starting from an initial guess \((\mathbf x_0,\lambda_0)\), this defines the Newton iteration for (2), provided the Jacobian \(J_F(\mathbf x_k,\lambda_k)\) is nonsingular.
