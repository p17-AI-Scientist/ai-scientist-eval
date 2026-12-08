Für alle \((x,y)\in(-3,3)^2\) gilt
\[
f(x,y)=\sin x\cos y.
\]
Da \(f\) nach A1 beliebig oft stetig differenzierbar ist, können die partiellen Ableitungen direkt berechnet werden.

Die ersten partiellen Ableitungen sind
\[
\partial_x f(x,y)=\cos x\cos y,
\qquad
\partial_y f(x,y)=-\sin x\sin y.
\]
Damit ist der Gradient
\[
\nabla f(x,y)
=
\begin{pmatrix}
\cos x\cos y\\[2mm]
-\sin x\sin y
\end{pmatrix}.
\]

Für die Hessische Matrix berechnen wir die zweiten partiellen Ableitungen:
\[
\partial_{xx} f(x,y)=-\sin x\cos y,
\]
\[
\partial_{xy} f(x,y)=\partial_y(\cos x\cos y)=-\cos x\sin y,
\]
\[
\partial_{yx} f(x,y)=\partial_x(-\sin x\sin y)=-\cos x\sin y,
\]
\[
\partial_{yy} f(x,y)=\partial_y(-\sin x\sin y)=-\sin x\cos y.
\]
Also ist die Hessische Matrix
\[
H_f(x,y)
=
\begin{pmatrix}
-\sin x\cos y & -\cos x\sin y\\[2mm]
-\cos x\sin y & -\sin x\cos y
\end{pmatrix}.
\]
Wegen \(\partial_{xy}f=\partial_{yx}f\) ist \(H_f(x,y)\) symmetrisch, wie es für eine \(C^2\)-Funktion zu erwarten ist.

Zusammenfassend gilt für alle \((x,y)\in(-3,3)^2\):
\[
\boxed{
\nabla f(x,y)
=
\begin{pmatrix}
\cos x\cos y\\
-\sin x\sin y
\end{pmatrix},
\qquad
H_f(x,y)
=
\begin{pmatrix}
-\sin x\cos y & -\cos x\sin y\\
-\cos x\sin y & -\sin x\cos y
\end{pmatrix}.
}
\]
