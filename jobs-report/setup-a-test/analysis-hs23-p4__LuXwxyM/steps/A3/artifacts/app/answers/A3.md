Für \(\lambda=3\) ist
\[
H=F+3G
=
\left(
yz-\log(z^2+1)\sin x,\;
xz+3z,\;
xy+3y+\frac{2z\cos x}{z^2+1}
\right).
\]
Definiere
\[
g:\mathbb R^3\to\mathbb R,\qquad
g(x,y,z)=yz(x+3)+\log(z^2+1)\cos x.
\]
Dann berechnen wir die partiellen Ableitungen:
\[
\frac{\partial g}{\partial x}
=
-\log(z^2+1)\sin x+yz
=
H_1(x,y,z),
\]
\[
\frac{\partial g}{\partial y}
=
z(x+3)
=
xz+3z
=
H_2(x,y,z),
\]
und
\[
\frac{\partial g}{\partial z}
=
y(x+3)+\frac{2z\cos x}{z^2+1}
=
xy+3y+\frac{2z\cos x}{z^2+1}
=
H_3(x,y,z).
\]
Somit gilt
\[
\nabla g=H.
\]
Also ist
\[
\boxed{g(x,y,z)=yz(x+3)+\log(z^2+1)\cos x}
\]
ein Potential für \(H\) (bis auf eine additive Konstante).
