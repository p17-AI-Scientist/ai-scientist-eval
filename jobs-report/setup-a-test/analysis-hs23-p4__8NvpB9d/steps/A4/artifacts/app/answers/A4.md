# A4: Berechnung des Wegintegrals

Aus A2 und A3 wissen wir, dass
\[
H=F+3G=\nabla g
\]
mit \(G(x,y,z)=(0,z,0)\) und
\[
g(x,y,z)=xyz+3yz+\log(z^2+1)\cos x.
\]
Damit gilt
\[
F=\nabla g-3G.
\]
Folglich ist
\[
\int_\gamma F\cdot d\vec s
=
g(\gamma(1))-g(\gamma(0))
-3\int_0^1 G(\gamma(t))\cdot \gamma'(t)\,dt.
\]

Für
\[
\gamma(t)=\left(\frac{\pi}{2}\cos(100\pi t),\,e^{-t^2},\,e^{t^2}\right)
\]
ist
\[
\gamma'(t)=\left(-50\pi^2\sin(100\pi t),\,-2te^{-t^2},\,2te^{t^2}\right).
\]
Da \(G(\gamma(t))=(0,e^{t^2},0)\), folgt
\[
G(\gamma(t))\cdot \gamma'(t)
=e^{t^2}\cdot(-2te^{-t^2})
=-2t.
\]
Somit ist
\[
\int_0^1 G(\gamma(t))\cdot \gamma'(t)\,dt
=
\int_0^1 -2t\,dt
=-1.
\]

Nun berechnen wir die Potentialwerte an den Endpunkten. Wegen
\[
\cos(100\pi)=1
\]
gilt
\[
\gamma(1)=\left(\frac{\pi}{2},e^{-1},e\right),
\qquad
\gamma(0)=\left(\frac{\pi}{2},1,1\right).
\]
Damit ist
\[
g(\gamma(1))
=
\frac{\pi}{2}\cdot e^{-1}\cdot e
+3e^{-1}e
+\log(e^2+1)\cos\frac{\pi}{2}
=
\frac{\pi}{2}+3,
\]
denn \(\cos\frac{\pi}{2}=0\). Ebenso ist
\[
g(\gamma(0))
=
\frac{\pi}{2}\cdot 1\cdot 1
+3\cdot1\cdot1
+\log 2\cdot \cos\frac{\pi}{2}
=
\frac{\pi}{2}+3.
\]
Also ist
\[
g(\gamma(1))-g(\gamma(0))=0.
\]
Einsetzen liefert
\[
\int_\gamma F\cdot d\vec s
=
0-3(-1)
=
\boxed{3}.
\]
