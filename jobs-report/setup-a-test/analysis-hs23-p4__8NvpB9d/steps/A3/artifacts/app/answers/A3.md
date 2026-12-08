# A3: Potential für \(H\)

Für \(\lambda=3\) ist
\[
H=F+3G
=\left(
yz-\log(z^2+1)\sin x,\;
xz+3z,\;
xy+3y+\frac{2z\cos x}{z^2+1}
\right).
\]
Wir behaupten, dass
\[
g:\mathbb R^3\to\mathbb R,\qquad
g(x,y,z)=xyz+3yz+\log(z^2+1)\cos x
\]
ein Potential für \(H\) ist.

Dazu berechnen wir die partiellen Ableitungen von \(g\). Es gilt
\[
\frac{\partial g}{\partial x}
=yz+\log(z^2+1)(-\sin x)
=yz-\log(z^2+1)\sin x,
\]
ferner
\[
\frac{\partial g}{\partial y}
=xz+3z,
\]
und schließlich
\[
\frac{\partial g}{\partial z}
=xy+3y+\cos x\cdot \frac{2z}{z^2+1}
=xy+3y+\frac{2z\cos x}{z^2+1}.
\]
Somit ist
\[
\nabla g(x,y,z)
=
\left(
yz-\log(z^2+1)\sin x,\;
xz+3z,\;
xy+3y+\frac{2z\cos x}{z^2+1}
\right)
=H(x,y,z).
\]
Also ist \(g\) ein Potential für \(H\), und \(H\) ist konservativ.
