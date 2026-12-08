Ein Potential für \(H=F+3G\) ist
\[
\boxed{g:\mathbb{R}^3\to\mathbb{R},\qquad g(x,y,z)=xyz+3yz+\cos(x)\log(z^2+1).}
\]

Denn für
\[
H=F+3G
=
\left(
yz-\log(z^2+1)\sin x,\quad xz+3z,\quad xy+3y+\frac{2z\cos x}{z^2+1}
\right)
\]
berechnen wir die partiellen Ableitungen von \(g\):
\[
\frac{\partial g}{\partial x}
=yz-\log(z^2+1)\sin x,
\]
\[
\frac{\partial g}{\partial y}
=xz+3z,
\]
und
\[
\frac{\partial g}{\partial z}
=xy+3y+\cos(x)\cdot\frac{2z}{z^2+1}
=xy+3y+\frac{2z\cos x}{z^2+1}.
\]
Somit gilt
\[
\nabla g(x,y,z)
=
\left(
\frac{\partial g}{\partial x},
\frac{\partial g}{\partial y},
\frac{\partial g}{\partial z}
\right)
=
H(x,y,z).
\]
Also ist \(g\) ein Potential für \(H\).
