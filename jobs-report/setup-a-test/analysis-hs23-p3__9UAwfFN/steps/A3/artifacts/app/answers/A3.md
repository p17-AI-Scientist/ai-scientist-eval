Die kritischen Punkte sind genau die Punkte \((x,y)\in(-3,3)\times(-3,3)\), für die
\[
\nabla f(x,y)=0
\]
gilt. Nach A2 ist
\[
\nabla f(x,y)=
\begin{pmatrix}
\cos(x)\cos(y)\\
-\sin(x)\sin(y)
\end{pmatrix}.
\]
Also muss das Gleichungssystem
\[
\cos(x)\cos(y)=0,
\qquad
\sin(x)\sin(y)=0
\]
erfüllt sein.

Wegen \(\cos(x)\cos(y)=0\) gilt \(\cos(x)=0\) oder \(\cos(y)=0\).

1. Falls \(\cos(x)=0\), so ist \(x=\frac{\pi}{2}+k\pi\). Im Intervall \((-3,3)\) kommen dafür nur
\[
x=\frac{\pi}{2}
\qquad\text{oder}\qquad
x=-\frac{\pi}{2}
\]
in Frage. Für diese Werte ist \(\sin(x)\neq 0\). Die zweite Gleichung \(\sin(x)\sin(y)=0\) erzwingt daher \(\sin(y)=0\). Im Intervall \((-3,3)\) ist das nur für \(y=0\) möglich, denn \(\pm\pi\notin(-3,3)\). Damit erhält man die kritischen Punkte
\[
\left(\frac{\pi}{2},0\right),\qquad
\left(-\frac{\pi}{2},0\right).
\]

2. Falls \(\cos(y)=0\), so folgt analog \(y=\pm\frac{\pi}{2}\). Wegen \(\sin(y)\neq 0\) erzwingt die zweite Gleichung \(\sin(x)=0\), und im Intervall \((-3,3)\) ist das nur für \(x=0\) möglich. Damit erhält man die kritischen Punkte
\[
\left(0,\frac{\pi}{2}\right),\qquad
\left(0,-\frac{\pi}{2}\right).
\]

Der Fall \(\cos(x)=0\) und \(\cos(y)=0\) gleichzeitig ist ausgeschlossen, weil dann \(\sin(x)\sin(y)\neq 0\) wäre und die zweite Gleichung nicht erfüllt ist.

Somit sind die kritischen Punkte von \(f\) genau
\[
\boxed{
\left(\frac{\pi}{2},0\right),\ 
\left(-\frac{\pi}{2},0\right),\ 
\left(0,\frac{\pi}{2}\right),\ 
\left(0,-\frac{\pi}{2}\right)
}.
\]
