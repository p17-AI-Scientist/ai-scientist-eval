Die kritischen Punkte sind genau die Punkte \((x,y)\in(-3,3)^2\), für die
\[
\nabla f(x,y)=0
\]
gilt. Nach A2 ist
\[
\nabla f(x,y)=
\begin{pmatrix}
\cos x\cos y\\
-\sin x\sin y
\end{pmatrix}.
\]
Also muss das Gleichungssystem
\[
\cos x\cos y=0
\qquad\text{und}\qquad
\sin x\sin y=0
\]
erfüllt sein.

Wegen \(\cos x\cos y=0\) gilt \(\cos x=0\) oder \(\cos y=0\).

1. Falls \(\cos x=0\), so ist \(x\in\{-\frac{\pi}{2},\frac{\pi}{2}\}\), da \(x\in(-3,3)\) und die Nullstellen von \(\cos\) in diesem Intervall genau \(\pm\frac{\pi}{2}\) sind. Dann ist \(\sin x=\pm1\neq0\). Aus \(\sin x\sin y=0\) folgt daher \(\sin y=0\). Die einzige Nullstelle von \(\sin\) in \((-3,3)\) ist \(y=0\), denn \(\pm\pi\notin(-3,3)\). Somit erhält man
\[
\left(\frac{\pi}{2},0\right)
\qquad\text{und}\qquad
\left(-\frac{\pi}{2},0\right).
\]

2. Falls \(\cos y=0\), so folgt analog \(y\in\{-\frac{\pi}{2},\frac{\pi}{2}\}\) und damit \(\sin y\neq0\). Aus \(\sin x\sin y=0\) ergibt sich \(\sin x=0\), also \(x=0\). Dies liefert
\[
\left(0,\frac{\pi}{2}\right)
\qquad\text{und}\qquad
\left(0,-\frac{\pi}{2}\right).
\]

Der Fall \(\cos x=\cos y=0\) ist wegen \(\sin x\sin y\neq0\) ausgeschlossen. Der Fall \(\sin x=\sin y=0\) liefert \(x=y=0\), erfüllt aber \(\cos x\cos y=1\neq0\) nicht.

Damit sind die kritischen Punkte von \(f\) genau
\[
\boxed{
\left(\frac{\pi}{2},0\right),\quad
\left(-\frac{\pi}{2},0\right),\quad
\left(0,\frac{\pi}{2}\right),\quad
\left(0,-\frac{\pi}{2}\right).
}
\]
