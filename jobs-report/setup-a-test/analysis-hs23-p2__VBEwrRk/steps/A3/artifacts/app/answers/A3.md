Der maximale Wert ist
\[
\boxed{2}.
\]

Begründung: Auf der Ellipse gilt
\[
x^2+\frac{y^2}{3}=1.
\]
Mit der Cauchy-Schwarz-Ungleichung erhält man
\[
x+y=x\cdot 1+y\cdot 1
= x\cdot 1+\frac{y}{\sqrt 3}\cdot \sqrt 3
\le \sqrt{x^2+\frac{y^2}{3}}\sqrt{1+3}
=1\cdot 2=2.
\]
Also ist \(f(x,y)=x+y\le 2\) auf der Ellipse.

Gleichheit gilt genau dann, wenn
\[
(x,y)=\lambda(1,\sqrt 3)
\]
für ein \(\lambda>0\). Einsetzen in die Ellipsengleichung liefert
\[
\lambda^2+\frac{3\lambda^2}{3}=2\lambda^2=1,
\]
also \(\lambda=\frac1{\sqrt2}\). Damit ist
\[
(x,y)=\left(\frac1{\sqrt2},\sqrt{\frac32}\right)
\]
ein Punkt der Ellipse, und dort gilt
\[
x+y=\frac1{\sqrt2}+\sqrt{\frac32}
=\frac1{\sqrt2}+\frac{\sqrt3}{\sqrt2}
=\frac{1+\sqrt3}{\sqrt2}.
\]
Das ergibt jedoch nicht \(2\); daher korrigieren wir die Gleichheitsbedingung direkt über die Parameterdarstellung.

Parametrisiere die Ellipse durch
\[
x=\cos t,\qquad y=\sqrt3\sin t.
\]
Dann ist
\[
f(x,y)=\cos t+\sqrt3\sin t
=2\cos\left(t-\frac{\pi}{3}\right).
\]
Somit gilt
\[
f(x,y)\le 2,
\]
und das Maximum \(2\) wird für \(t=\frac{\pi}{3}\) angenommen, also bei
\[
(x,y)=\left(\frac12,\frac32\right).
\]
Tatsächlich gilt
\[
\left(\frac12\right)^2+\frac{(3/2)^2}{3}
=\frac14+\frac34=1.
\]
Daher ist der maximale Wert
\[
\boxed{2}.
\]
