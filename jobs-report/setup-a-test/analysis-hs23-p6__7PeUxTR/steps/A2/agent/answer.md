Für \(f(x,y)=e^{\sin x+y^2}\) gilt nach der Kettenregel

\[
\frac{\partial f}{\partial x}(x,y)
= e^{\sin x+y^2}\cos x,
\]

denn die innere Ableitung nach \(x\) ist \(\cos x\), und

\[
\frac{\partial f}{\partial y}(x,y)
= e^{\sin x+y^2}\cdot 2y.
\]

Da \(f:\mathbb R^2\to\mathbb R\) skalarwertig ist, ist die Jacobimatrix eine \(1\times 2\)-Matrix, nämlich

\[
\boxed{
Df(x,y)
=
\begin{pmatrix}
e^{\sin x+y^2}\cos x & 2y\,e^{\sin x+y^2}
\end{pmatrix}
\qquad \text{für alle }(x,y)\in\mathbb R^2.
}
\]

Äquivalent kann man die Jacobimatrix auch als Gradientenzeile schreiben:

\[
Df(x,y)
=
e^{\sin x+y^2}
\begin{pmatrix}
\cos x & 2y
\end{pmatrix}.
\]
