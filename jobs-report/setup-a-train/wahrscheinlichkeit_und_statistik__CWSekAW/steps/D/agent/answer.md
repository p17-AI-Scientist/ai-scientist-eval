Sei \(Y\sim \mathrm{Exp}(\lambda)\) mit \(\lambda=-\log(0.95)\) und \(Z\sim \mathrm{Exp}(\mu)\). Dabei sind \(Y\) und \(Z\) unabhängig. Gesucht ist
\[
\mathbb{P}(Z>Y).
\]
Da \(Y\) eine stetige Verteilung besitzt, gilt \(\mathbb{P}(Z=Y)=0\), und somit
\[
\mathbb{P}(Z>Y)=\mathbb{P}(Y<Z).
\]
Mit der Dichte \(f_Y(y)=\lambda e^{-\lambda y}\) für \(y\ge 0\) und der Überlebensfunktion
\[
\mathbb{P}(Z>y)=e^{-\mu y}
\]
folgt
\[
\mathbb{P}(Y<Z)
= \int_0^\infty \mathbb{P}(Z>y)\, f_Y(y)\,dy
= \int_0^\infty e^{-\mu y}\lambda e^{-\lambda y}\,dy.
\]
Also
\[
\mathbb{P}(Y<Z)
= \lambda\int_0^\infty e^{-(\lambda+\mu)y}\,dy
= \lambda\cdot \frac{1}{\lambda+\mu}
= \frac{\lambda}{\lambda+\mu}.
\]
Somit ist
\[
\boxed{\mathbb{P}(Z>Y)=\frac{\lambda}{\lambda+\mu}
= \frac{-\log(0.95)}{-\log(0.95)+\mu}.}
\]
Falls \(\mu>0\) ist, ist dies auch gleich
\[
\frac{-\log(0.95)}{\mu-\log(0.95)}.
\]
