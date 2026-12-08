Für \(H=F+\lambda G\) gilt
\[
H(x,y,z)=\left(P,\;Q+\lambda z,\;R\right),
\]
wobei
\[
P=yz-\log(z^2+1)\sin x,\qquad Q=xz,\qquad R=xy+3y+\frac{2z\cos x}{z^2+1}.
\]
Aus der Rechnung zu A1 ist
\[
\operatorname{rot}F=(3,0,0).
\]
Für \(G=(0,z,0)\) berechnen wir
\[
\operatorname{rot}G
=
\left(
\frac{\partial G_3}{\partial y}-\frac{\partial G_2}{\partial z},
\frac{\partial G_1}{\partial z}-\frac{\partial G_3}{\partial x},
\frac{\partial G_2}{\partial x}-\frac{\partial G_1}{\partial y}
\right)
=
(0-1,0-0,0-0)=(-1,0,0).
\]
Damit folgt
\[
\operatorname{rot}H
=
\operatorname{rot}F+\lambda\operatorname{rot}G
=
(3-\lambda,0,0).
\]
Da \(\mathbb{R}^3\) einfach zusammenhängend ist, ist ein Vektorfeld genau dann konservativ, wenn seine Rotation verschwindet. Also muss
\[
3-\lambda=0
\]
gelten, d.h.
\[
\boxed{\lambda=3}.
\]

Zur Kontrolle geben wir für \(\lambda=3\) ein Potential an:
\[
H=F+3G
=
\left(
yz-\log(z^2+1)\sin x,\quad xz+3z,\quad xy+3y+\frac{2z\cos x}{z^2+1}
\right).
\]
Setze
\[
\varphi(x,y,z)=xyz+3yz+\log(z^2+1)\cos x.
\]
Dann ist
\[
\frac{\partial\varphi}{\partial x}
=yz-\log(z^2+1)\sin x,
\]
\[
\frac{\partial\varphi}{\partial y}
=xz+3z,
\]
und
\[
\frac{\partial\varphi}{\partial z}
=xy+3y+\frac{2z}{z^2+1}\cos x.
\]
Somit gilt
\[
\nabla\varphi=H.
\]
Also ist \(H\) für \(\lambda=3\) konservativ.
