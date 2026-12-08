# A2: Wahl von \(\lambda\)

Für \(H=F+\lambda G\) gilt
\[
H(x,y,z)=\left(yz-\log(z^2+1)\sin x,\; xz+\lambda z,\; xy+3y+\frac{2z\cos x}{z^2+1}\right).
\]
Damit \(H\) konservativ sein kann, muss insbesondere
\[
\frac{\partial H_3}{\partial y}
=
\frac{\partial H_2}{\partial z}
\]
gelten. Es ist
\[
\frac{\partial H_3}{\partial y}=x+3
\]
und
\[
\frac{\partial H_2}{\partial z}=x+\lambda.
\]
Also muss
\[
x+3=x+\lambda
\]
sein, woraus
\[
\lambda=3
\]
folgt.

Tatsächlich ist für \(\lambda=3\) das Vektorfeld \(H=F+3G\) konservativ, denn die Funktion
\[
\varphi(x,y,z)=xyz+3yz+\log(z^2+1)\cos x
\]
erfüllt
\[
\nabla\varphi
=
\left(yz-\log(z^2+1)\sin x,\; xz+3z,\; xy+3y+\frac{2z\cos x}{z^2+1}\right)
=
H.
\]
Somit ist
\[
\boxed{\lambda=3}
\]
eine geeignete Wahl.
