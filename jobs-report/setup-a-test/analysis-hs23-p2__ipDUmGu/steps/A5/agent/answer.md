In Kugelkoordinaten
\[
x=\rho\cos\varphi\sin\vartheta,\qquad
y=\rho\sin\varphi\sin\vartheta,\qquad
z=\rho\cos\vartheta
\]
gilt
\[
x^2+y^2+z^2=\rho^2,\qquad
dx\,dy\,dz=\rho^2\sin\vartheta\,d\rho\,d\vartheta\,d\varphi.
\]
Die Menge
\[
U=\{(x,y,z):1\le x^2+y^2+z^2\le 2\}
\]
entspricht daher
\[
1\le \rho\le \sqrt2,\qquad
0\le \vartheta\le \pi,\qquad
0\le \varphi\le 2\pi.
\]
Somit ist
\[
\begin{aligned}
\int_U \frac{1}{x^2+y^2+z^2}\,dx\,dy\,dz
&=\int_0^{2\pi}\int_0^\pi\int_1^{\sqrt2}
\frac{1}{\rho^2}\,\rho^2\sin\vartheta\,d\rho\,d\vartheta\,d\varphi\\
&=\left(\int_1^{\sqrt2}d\rho\right)
\left(\int_0^\pi\sin\vartheta\,d\vartheta\right)
\left(\int_0^{2\pi}d\varphi\right)\\
&=(\sqrt2-1)\cdot 2\cdot 2\pi\\
&=4\pi(\sqrt2-1).
\end{aligned}
\]

\[
\boxed{4\pi(\sqrt2-1)}
\]
