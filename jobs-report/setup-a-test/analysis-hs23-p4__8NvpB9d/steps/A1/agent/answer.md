# A1: \(F\) ist nicht konservativ

Angenommen, \(F\) wäre konservativ. Dann gäbe es ein \(C^2\)-Potential \(\varphi:\mathbb R^3\to\mathbb R\) mit
\[
F=\nabla \varphi.
\]
Insbesondere müsste für die zweite und dritte Komponente gelten
\[
Q(x,y,z)=xz=\frac{\partial \varphi}{\partial y}(x,y,z)
\]
und
\[
R(x,y,z)=xy+3y+\frac{2z\cos x}{z^2+1}
=\frac{\partial \varphi}{\partial z}(x,y,z).
\]
Nach dem Satz von Schwarz müssten daher die gemischten partiellen Ableitungen übereinstimmen:
\[
\frac{\partial Q}{\partial z}
=\frac{\partial^2\varphi}{\partial z\,\partial y}
=
\frac{\partial^2\varphi}{\partial y\,\partial z}
=
\frac{\partial R}{\partial y}.
\]
Nun berechnen wir
\[
\frac{\partial Q}{\partial z}(x,y,z)=\frac{\partial}{\partial z}(xz)=x
\]
und
\[
\frac{\partial R}{\partial y}(x,y,z)
=
\frac{\partial}{\partial y}\left(xy+3y+\frac{2z\cos x}{z^2+1}\right)
=x+3.
\]
Somit wäre \(x=x+3\), also \(0=3\), ein Widerspruch.

Also existiert kein solches Potential \(\varphi\). Folglich ist \(F\) nicht konservativ.
