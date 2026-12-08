\[
\boxed{4\pi(\sqrt{2}-1)}
\]

Begründung: Wir verwenden Kugelkoordinaten
\[
x=r\sin\theta\cos\varphi,\qquad
y=r\sin\theta\sin\varphi,\qquad
z=r\cos\theta
\]
mit
\[
r\ge 0,\quad 0\le \theta\le \pi,\quad 0\le \varphi\le 2\pi.
\]
Das Volumenelement ist
\[
dx\,dy\,dz=r^2\sin\theta\,dr\,d\theta\,d\varphi.
\]
Die Menge \(U\) wird beschrieben durch
\[
1\le r^2\le 2
\quad\Longleftrightarrow\quad
1\le r\le \sqrt{2}.
\]
Der Integrand ist
\[
\frac{1}{x^2+y^2+z^2}=\frac{1}{r^2}.
\]
Damit gilt
\[
\begin{aligned}
\int_U \frac{1}{x^2+y^2+z^2}\,dx\,dy\,dz
&=\int_0^{2\pi}\int_0^\pi\int_1^{\sqrt 2}
\frac{1}{r^2}\,r^2\sin\theta\,dr\,d\theta\,d\varphi\\
&=\left(\int_0^{2\pi}d\varphi\right)
\left(\int_0^\pi \sin\theta\,d\theta\right)
\left(\int_1^{\sqrt 2}dr\right)\\
&=2\pi\cdot 2\cdot(\sqrt 2-1)\\
&=4\pi(\sqrt 2-1).
\end{aligned}
\]
Also ist
\[
\boxed{4\pi(\sqrt{2}-1)}.
\]
