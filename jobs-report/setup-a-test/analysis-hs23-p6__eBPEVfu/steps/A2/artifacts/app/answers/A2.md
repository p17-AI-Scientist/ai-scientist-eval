Die Jacobimatrix von \(f\) ist die \(1\times 2\)-Matrix der partiellen Ableitungen. Mit
\[
f(x,y)=e^{\sin x+y^2}
\]
gilt nach der Kettenregel
\[
\frac{\partial f}{\partial x}(x,y)
= e^{\sin x+y^2}\cos x
\]
und
\[
\frac{\partial f}{\partial y}(x,y)
= e^{\sin x+y^2}\cdot 2y.
\]
Daher ist für alle \((x,y)\in\mathbb R^2\)
\[
\boxed{
J_f(x,y)
=
\begin{pmatrix}
e^{\sin x+y^2}\cos x & 2y\,e^{\sin x+y^2}
\end{pmatrix}.
}
\]
