Sei
\[
H=F+3G.
\]
Aus A2/A3 ist \(H\) konservativ mit Potential
\[
g(x,y,z)=xyz+3yz+\cos(x)\log(z^2+1).
\]
Wegen
\[
F=H-3G
\]
gilt für das Wegintegral
\[
\int_\gamma F\cdot d\vec s
=
\int_\gamma H\cdot d\vec s
-3\int_\gamma G\cdot d\vec s.
\]

Zunächst berechnen wir den Beitrag von \(H\). Da \(H=\nabla g\) konservativ ist, gilt
\[
\int_\gamma H\cdot d\vec s
=
g(\gamma(1))-g(\gamma(0)).
\]
Nun ist
\[
\gamma(0)=\left(\frac{\pi}{2},1,1\right),
\qquad
\gamma(1)=\left(\frac{\pi}{2},e^{-1},e\right).
\]
Wegen \(\cos(\pi/2)=0\) folgt
\[
g(\gamma(0))
=1\cdot 1\left(\frac{\pi}{2}+3\right)
=\frac{\pi}{2}+3,
\]
und
\[
g(\gamma(1))
=e^{-1}\cdot e\left(\frac{\pi}{2}+3\right)
=\frac{\pi}{2}+3.
\]
Also ist
\[
\int_\gamma H\cdot d\vec s=0.
\]

Für \(G(x,y,z)=(0,z,0)\) gilt entlang \(\gamma\)
\[
G(\gamma(t))=(0,e^{t^2},0).
\]
Ferner ist
\[
\gamma'(t)=\left(-\frac{\pi}{2}\sin(100\pi t)\cdot 100\pi,\; -2te^{-t^2},\; 2te^{t^2}\right).
\]
Damit folgt
\[
G(\gamma(t))\cdot \gamma'(t)
=
e^{t^2}\cdot(-2te^{-t^2})
=
-2t.
\]
Somit ist
\[
\int_\gamma G\cdot d\vec s
=
\int_0^1 -2t\,dt
=
[-t^2]_0^1
=
-1.
\]
Einsetzen liefert
\[
\int_\gamma F\cdot d\vec s
=
0-3(-1)
=
3.
\]

\[
\boxed{\displaystyle \int_\gamma F\cdot d\vec s=3}
\]
