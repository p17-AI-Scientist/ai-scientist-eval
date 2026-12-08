Sei \(F=(F_1,F_2,F_3)\). Wir berechnen die Rotation \(\nabla\times F\). Zunächst gilt
\[
F_1=yz-\log(z^2+1)\sin x,\qquad
F_2=xz,\qquad
F_3=xy+3y+\frac{2z\cos x}{z^2+1}.
\]
Dann ist
\[
\nabla\times F
=
\left(
\frac{\partial F_3}{\partial y}-\frac{\partial F_2}{\partial z},
\frac{\partial F_1}{\partial z}-\frac{\partial F_3}{\partial x},
\frac{\partial F_2}{\partial x}-\frac{\partial F_1}{\partial y}
\right).
\]
Wir berechnen die Komponenten:
\[
\frac{\partial F_3}{\partial y}=x+3,\qquad
\frac{\partial F_2}{\partial z}=x,
\]
also
\[
\frac{\partial F_3}{\partial y}-\frac{\partial F_2}{\partial z}=3.
\]
Ferner ist
\[
\frac{\partial F_1}{\partial z}
=y-\frac{2z\sin x}{z^2+1},
\]
und
\[
\frac{\partial F_3}{\partial x}
=y-\frac{2z\sin x}{z^2+1},
\]
also verschwindet die zweite Komponente. Schließlich gilt
\[
\frac{\partial F_2}{\partial x}=z,\qquad
\frac{\partial F_1}{\partial y}=z,
\]
also verschwindet auch die dritte Komponente. Damit erhält man
\[
\nabla\times F=(3,0,0)\neq(0,0,0).
\]
Ein konservatives Vektorfeld besitzt notwendigerweise verschwindende Rotation. Da hier \(\nabla\times F\neq 0\) ist, kann \(F\) nicht konservativ sein.
