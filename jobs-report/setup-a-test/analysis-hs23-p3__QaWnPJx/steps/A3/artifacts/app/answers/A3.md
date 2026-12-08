Die kritischen Punkte sind die Punkte \((x,y)\in(-3,3)^2\) mit
\[
\nabla f(x,y)=\begin{pmatrix}0\\0\end{pmatrix}.
\]
Mit
\[
\nabla f(x,y)=
\begin{pmatrix}
\cos x\cos y\\
-\sin x\sin y
\end{pmatrix}
\]
ergibt sich das Gleichungssystem
\[
\cos x\cos y=0,
\qquad
\sin x\sin y=0.
\]

Aus \(\cos x\cos y=0\) folgt \(\cos x=0\) oder \(\cos y=0\).

1. **Fall \(\cos x=0\).**  
   Wegen \(x\in(-3,3)\) gilt dann
   \[
   x=\frac{\pi}{2}\quad\text{oder}\quad x=-\frac{\pi}{2}.
   \]
   Für diese \(x\) ist \(\sin x=\pm1\neq0\). Die zweite Gleichung
   \[
   \sin x\sin y=0
   \]
   liefert daher \(\sin y=0\). Im Intervall \((-3,3)\) ist das nur für \(y=0\) möglich, denn \(\pm\pi\notin(-3,3)\).  
   Damit erhält man die Punkte
   \[
   \left(\frac{\pi}{2},0\right),
   \qquad
   \left(-\frac{\pi}{2},0\right).
   \]

2. **Fall \(\cos y=0\).**  
   Dann ist
   \[
   y=\frac{\pi}{2}\quad\text{oder}\quad y=-\frac{\pi}{2}.
   \]
   Wegen \(\sin y=\pm1\neq0\) folgt aus \(\sin x\sin y=0\), dass \(\sin x=0\) gelten muss. Im Intervall \((-3,3)\) ist das nur für \(x=0\) möglich.  
   Damit erhält man die Punkte
   \[
   \left(0,\frac{\pi}{2}\right),
   \qquad
   \left(0,-\frac{\pi}{2}\right).
   \]

Der Fall \(\cos x=0\) und \(\cos y=0\) zugleich liefert keine Lösung, da dann \(\sin x\sin y=\pm1\neq0\) wäre.

Somit sind die kritischen Punkte von \(f\) im Definitionsbereich
\[
\boxed{
\left(\frac{\pi}{2},0\right),\;
\left(-\frac{\pi}{2},0\right),\;
\left(0,\frac{\pi}{2}\right),\;
\left(0,-\frac{\pi}{2}\right)
}.
\]
