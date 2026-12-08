# Newton iteration for the nonlinear system

Define
\[
F(\mathbf x)=\bigl(\mathbf A+\|\mathbf x\|_2^2\mathbf I\bigr)\mathbf x-\mathbf b
= \mathbf A\mathbf x+\|\mathbf x\|_2^2\mathbf x-\mathbf b.
\]
We seek a root of \(F(\mathbf x)=0\). For a direction \(\mathbf h\in\mathbb R^n\),
\[
F'(\mathbf x)\mathbf h
=
\mathbf A\mathbf h
+2(\mathbf x^T\mathbf h)\mathbf x
+\|\mathbf x\|_2^2\mathbf h
=
\left(\mathbf A+\|\mathbf x\|_2^2\mathbf I
+2\mathbf x\mathbf x^T\right)\mathbf h.
\]
Hence the Jacobian is
\[
J(\mathbf x)=F'(\mathbf x)
=
\mathbf A+\|\mathbf x\|_2^2\mathbf I+2\mathbf x\mathbf x^T.
\]
Newton's method with initial guess \(\mathbf x^0\) is therefore: for \(k=0,1,2,\dots\), solve
\[
J(\mathbf x^k)\bigl(\mathbf x^{k+1}-\mathbf x^k\bigr)
=
-F(\mathbf x^k),
\]
i.e.
\[
\boxed{
\left(\mathbf A+\|\mathbf x^k\|_2^2\mathbf I
+2\mathbf x^k(\mathbf x^k)^T\right)
\bigl(\mathbf x^{k+1}-\mathbf x^k\bigr)
=
\mathbf b-\left(\mathbf A+\|\mathbf x^k\|_2^2\mathbf I\right)\mathbf x^k.
}
\]
Equivalently,
\[
\boxed{
\mathbf x^{k+1}
=
\mathbf x^k
+
\left(\mathbf A+\|\mathbf x^k\|_2^2\mathbf I
+2\mathbf x^k(\mathbf x^k)^T\right)^{-1}
\left[
\mathbf b-\left(\mathbf A+\|\mathbf x^k\|_2^2\mathbf I\right)\mathbf x^k
\right].
}
\]
Using \(\|\mathbf x^k\|_2^2=(\mathbf x^k)^T\mathbf x^k\), this can also be written in the equivalent linear-system form
\[
\boxed{
\left(\mathbf A+\|\mathbf x^k\|_2^2\mathbf I
+2\mathbf x^k(\mathbf x^k)^T\right)\mathbf x^{k+1}
=
\mathbf b+2\|\mathbf x^k\|_2^2\,\mathbf x^k,
\qquad k=0,1,2,\dots
}
\]
with a chosen initial vector \(\mathbf x^0\) (for example, \(\mathbf x^0=\mathbf 0\)). The matrix on the left is invertible because \(\mathbf A\) is s.p.d., \(\|\mathbf x^k\|_2^2\mathbf I\) is positive definite, and \(2\mathbf x^k(\mathbf x^k)^T\) is positive semidefinite.
