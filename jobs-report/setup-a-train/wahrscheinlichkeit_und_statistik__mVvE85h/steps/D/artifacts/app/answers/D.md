Da \(Y\) und \(Z\) unabhängig sind und \(Y\) die stetige Dichte
\[
f_Y(y)=\lambda e^{-\lambda y},\qquad y\ge 0,
\]
besitzt, gilt
\[
\mathbb P(Z>Y)
=\int_0^\infty \mathbb P(Z>Y\mid Y=y)\,f_Y(y)\,dy.
\]
Wegen der Unabhängigkeit ist
\[
\mathbb P(Z>Y\mid Y=y)=\mathbb P(Z>y)=e^{-\mu y}.
\]
Somit folgt
\[
\mathbb P(Z>Y)
=\int_0^\infty e^{-\mu y}\lambda e^{-\lambda y}\,dy
=\lambda\int_0^\infty e^{-(\lambda+\mu)y}\,dy
=\lambda\cdot \frac{1}{\lambda+\mu}.
\]
Also ist
\[
\mathbb P(Z>Y)=\frac{\lambda}{\lambda+\mu}.
\]
Mit \(\lambda=-\log(0.95)\) ergibt sich
\[
\mathbb P(Z>Y)
=\frac{-\log(0.95)}{-\log(0.95)+\mu}.
\]
Da \(Y\) und \(Z\) stetig verteilt sind, gilt \(\mathbb P(Y=Z)=0\); die Wahrscheinlichkeit, dass die zweite Sonde eine längere Lebensdauer als die erste hat, ist daher
\[
\boxed{\mathbb P(Z>Y)=\frac{\lambda}{\lambda+\mu}
=\frac{-\log(0.95)}{-\log(0.95)+\mu}}.
\]
