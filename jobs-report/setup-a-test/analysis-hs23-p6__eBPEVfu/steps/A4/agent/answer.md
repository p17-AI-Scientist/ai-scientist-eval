Es gilt
\[
f(x,y)=e^{\sin x+y^2},
\]
also nach A2
\[
J_f(x,y)=\begin{pmatrix}
e^{\sin x+y^2}\cos x & 2y\,e^{\sin x+y^2}
\end{pmatrix}.
\]
Weiter ist
\[
g(t)=\bigl(x(t),y(t)\bigr)
=\left(-t,\sqrt{\ln(t^2+4)+\sin t}\right).
\]
Der Ausdruck unter der Wurzel ist für alle \(t\in\mathbb R\) positiv, denn
\[
\ln(t^2+4)+\sin t\ge \ln 4-1>0.
\]
Somit ist \(g\) auf ganz \(\mathbb R\) differenzierbar, und
\[
J_g(t)=
\begin{pmatrix}
x'(t)\\
y'(t)
\end{pmatrix}
=
\begin{pmatrix}
-1\\
\dfrac{2t/(t^2+4)+\cos t}{2\sqrt{\ln(t^2+4)+\sin t}}
\end{pmatrix}.
\]
Damit berechnet sich das Produkt zu
\[
J_f(g(t))J_g(t)
=
e^{\sin x(t)+y(t)^2}\cos x(t)\cdot(-1)
+
2y(t)e^{\sin x(t)+y(t)^2}\cdot y'(t).
\]
Nun ist
\[
x(t)=-t,\qquad
y(t)^2=\ln(t^2+4)+\sin t,
\]
also
\[
\sin x(t)+y(t)^2
=
\sin(-t)+\ln(t^2+4)+\sin t
=
\ln(t^2+4).
\]
Daher gilt
\[
e^{\sin x(t)+y(t)^2}=e^{\ln(t^2+4)}=t^2+4
\]
und
\[
\cos x(t)=\cos(-t)=\cos t.
\]
Außerdem folgt mit \(y(t)=\sqrt{\ln(t^2+4)+\sin t}\)
\[
2y(t)y'(t)
=
\frac{2t}{t^2+4}+\cos t.
\]
Einsetzen liefert
\[
\begin{aligned}
J_f(g(t))J_g(t)
&=
(t^2+4)\left(-\cos t+\frac{2t}{t^2+4}+\cos t\right)\\
&=
(t^2+4)\cdot\frac{2t}{t^2+4}
=
2t.
\end{aligned}
\]
Also gilt für alle \(t\in\mathbb R\)
\[
\boxed{J_f(g(t))J_g(t)=2t.}
\]
Das Produkt ist eine \(1\times 1\)-Matrix, wird hier also mit der reellen Zahl \(2t\) identifiziert.
