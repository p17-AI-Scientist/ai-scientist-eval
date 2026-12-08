Der zulässige Bereich ist die Ellipse
\[
E=\left\{(x,y)\in\mathbb R^2:\ x^2+\frac13y^2=1\right\}.
\]
Da \(E\) kompakt ist und \(f(x,y)=x+y\) stetig ist, nimmt \(f\) auf \(E\) ein Maximum an. Wir verwenden die Lagrange-Multiplikatoren für die Nebenbedingung
\[
g(x,y)=x^2+\frac13y^2-1=0.
\]
Es gilt
\[
\nabla f(x,y)=(1,1),\qquad
\nabla g(x,y)=\left(2x,\frac{2y}{3}\right).
\]
Im Extremum muss also
\[
(1,1)=\lambda\left(2x,\frac{2y}{3}\right)
\]
für ein \(\lambda\in\mathbb R\) gelten. Daraus folgt
\[
1=2\lambda x,\qquad 1=\frac{2\lambda y}{3}.
\]
Insbesondere ist \(\lambda\neq 0\), und durch Gleichsetzen erhält man
\[
2\lambda x=\frac{2\lambda y}{3}
\quad\Longrightarrow\quad
x=\frac y3
\quad\Longrightarrow\quad
y=3x.
\]
Einsetzen in die Nebenbedingung ergibt
\[
x^2+\frac13(3x)^2=1
\quad\Longrightarrow\quad
x^2+3x^2=1
\quad\Longrightarrow\quad
4x^2=1.
\]
Also
\[
x=\pm \frac12,\qquad y=\pm \frac32
\]
mit übereinstimmendem Vorzeichen. Die Funktionswerte sind
\[
f\left(\frac12,\frac32\right)=\frac12+\frac32=2,
\qquad
f\left(-\frac12,-\frac32\right)=-\frac12-\frac32=-2.
\]
Somit ist der maximale Wert \(2\).

\[
\boxed{\max_{x^2+\frac13y^2=1}(x+y)=2}
\]

Er wird an der Stelle \(\left(\frac12,\frac32\right)\) angenommen.
