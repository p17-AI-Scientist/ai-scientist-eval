Mit Kugelkoordinaten
\[
x=r\sin\theta\cos\varphi,\qquad
y=r\sin\theta\sin\varphi,\qquad
z=r\cos\theta
\]
gilt
\[
x^2+y^2+z^2=r^2,\qquad dx\,dy\,dz=r^2\sin\theta\,dr\,d\theta\,d\varphi.
\]
Die Menge \(U\) entspricht daher
\[
1\le r^2\le 2 \quad\Longleftrightarrow\quad 1\le r\le \sqrt2,
\]
mit \(0\le\theta\le\pi\) und \(0\le\varphi\le2\pi\). Also ist
\[
\begin{aligned}
\int_U \frac{1}{x^2+y^2+z^2}\,dx\,dy\,dz
&=\int_0^{2\pi}\int_0^\pi\int_1^{\sqrt2}
\frac{1}{r^2}\,r^2\sin\theta\,dr\,d\theta\,d\varphi\\
&=\int_0^{2\pi}\int_0^\pi\int_1^{\sqrt2}
\sin\theta\,dr\,d\theta\,d\varphi\\
&=\left(\int_0^{2\pi}d\varphi\right)
\left(\int_0^\pi\sin\theta\,d\theta\right)
\left(\int_1^{\sqrt2}dr\right)\\
&=2\pi\cdot2\cdot(\sqrt2-1)\\
&=4\pi(\sqrt2-1).
\end{aligned}
\]
Somit gilt
\[
\boxed{\displaystyle \int_U \frac{1}{x^2+y^2+z^2}\,dx\,dy\,dz=4\pi(\sqrt2-1).}
\]
