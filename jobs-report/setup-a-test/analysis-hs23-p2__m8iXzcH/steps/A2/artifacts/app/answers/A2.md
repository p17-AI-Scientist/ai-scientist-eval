Sei
\[
g(x,y)=\ln(1+\sin x+y),\qquad h(x,y)=e^{y^2},
\]
also \(f=gh\). Bei \((0,0)\) gilt
\[
g(0,0)=0,\quad h(0,0)=1,
\]
und
\[
g_x=\frac{\cos x}{1+\sin x+y},\qquad g_y=\frac{1}{1+\sin x+y}.
\]
Damit ist
\[
f_x(0,0)=1,\qquad f_y(0,0)=1.
\]
Für die zweiten Ableitungen erhält man
\[
g_{xx}(0,0)=-1,\qquad g_{xy}(0,0)=-1,\qquad g_{yy}(0,0)=-1,
\]
sowie
\[
h_x(0,0)=h_{xx}(0,0)=h_{xy}(0,0)=0,\qquad h_{yy}(0,0)=2.
\]
Mit der Produktregel folgt
\[
f_{xx}(0,0)=-1,\qquad f_{xy}(0,0)=-1,\qquad f_{yy}(0,0)=-1.
\]
Also ist die Hessesche Matrix bei \((0,0)\)
\[
H_f(0,0)=
\begin{pmatrix}
-1 & -1\\
-1 & -1
\end{pmatrix}.
\]
Das zweite Taylorpolynom um \((0,0)\) ist daher
\[
T_2f((0,0);(x,y))
= x+y+\frac12\left(-x^2-2xy-y^2\right)
= x+y-\frac12(x+y)^2.
\]

\[
\boxed{
T_2f((0,0);(x,y))=x+y-\frac12(x+y)^2,
\qquad
H_f(0,0)=
\begin{pmatrix}
-1 & -1\\
-1 & -1
\end{pmatrix}.
}
\]
