Da \(Y\sim \mathrm{Exp}(\lambda)\) und \(Z\sim \mathrm{Exp}(\mu)\) unabhängig sind, hat \(Y\) die Dichte
\[
f_Y(y)=\lambda e^{-\lambda y},\qquad y\ge 0,
\]
und für die Überlebensfunktion von \(Z\) gilt
\[
P[Z>y]=e^{-\mu y},\qquad y\ge 0.
\]
Mit dem Satz von der totalen Wahrscheinlichkeit bzw. Fubini folgt
\[
P[Z>Y]
=\int_0^\infty P[Z>y]\,f_Y(y)\,dy
=\int_0^\infty e^{-\mu y}\lambda e^{-\lambda y}\,dy
=\lambda\int_0^\infty e^{-(\lambda+\mu)y}\,dy.
\]
Damit ist
\[
P[Z>Y]
=\lambda\cdot \frac{1}{\lambda+\mu}
=\frac{\lambda}{\lambda+\mu}.
\]
Wegen \(\lambda=-\log(0.95)\) kann man dies auch schreiben als
\[
P[Z>Y]
=\frac{-\log(0.95)}{-\log(0.95)+\mu}.
\]
Also beträgt die gesuchte Wahrscheinlichkeit
\[
\boxed{P[Z>Y]=\frac{\lambda}{\lambda+\mu}}
\]
bzw. mit \(\lambda=-\log(0.95)\)
\[
\boxed{P[Z>Y]=\frac{-\log(0.95)}{-\log(0.95)+\mu}}.
\]
