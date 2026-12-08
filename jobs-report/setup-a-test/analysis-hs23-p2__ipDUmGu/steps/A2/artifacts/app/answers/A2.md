Sei
\[
f(x,y)=\ln(1+\sin x+y)\,e^{y^2}.
\]
Dann ist
\[
f(0,0)=\ln(1)\cdot 1=0.
\]
Mit
\[
\frac1{1+\sin x+y}\bigg|_{(0,0)}=1,\qquad
\cos(0)=1,\qquad
\left.\frac{d}{dy}e^{y^2}\right|_{0}=0,\qquad
\left.\frac{d^2}{dy^2}e^{y^2}\right|_{0}=2
\]
erhält man
\[
\nabla f(0,0)=(1,1)
\]
und
\[
H_f(0,0)=
\begin{pmatrix}
-1 & -1\\
-1 & -1
\end{pmatrix}.
\]
Somit lautet das zweite Taylorpolynom bei \((0,0)\)
\[
T_2f(x,y)=x+y+\frac12
\begin{pmatrix}x&y\end{pmatrix}
\begin{pmatrix}-1&-1\\-1&-1\end{pmatrix}
\begin{pmatrix}x\\y\end{pmatrix}
=
x+y-\frac12 x^2-xy-\frac12 y^2
=
x+y-\frac12(x+y)^2.
\]

Antwort:
\[
\boxed{
T_2f(x,y)=x+y-\frac12x^2-xy-\frac12y^2
}
\]
und
\[
\boxed{
H_f(0,0)=
\begin{pmatrix}
-1 & -1\\
-1 & -1
\end{pmatrix}.
}
\]
