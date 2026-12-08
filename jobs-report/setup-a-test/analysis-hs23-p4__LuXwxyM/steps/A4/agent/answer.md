Aus Aufgabe A2 bzw. A3 ist bekannt:
\[
H=F+3G
\]
ist konservativ mit Potential
\[
g(x,y,z)=yz(x+3)+\log(z^2+1)\cos x.
\]
Also gilt
\[
F=H-3G.
\]
Damit zerlegen wir das Wegintegral:
\[
\int_\gamma F\cdot d\vec s
=
\int_\gamma H\cdot d\vec s
-3\int_\gamma G\cdot d\vec s.
\]

Wegen \(\nabla g=H\) ist
\[
\int_\gamma H\cdot d\vec s
=
g(\gamma(1))-g(\gamma(0)).
\]
Für
\[
\gamma(t)=\left(\frac{\pi}{2}\cos(100\pi t),\,e^{-t^2},\,e^{t^2}\right)
\]
gilt
\[
\cos(100\pi\cdot 0)=\cos(100\pi\cdot 1)=1,
\]
also
\[
x(0)=x(1)=\frac{\pi}{2}.
\]
Damit ist \(\cos x=0\) an beiden Endpunkten, und außerdem gilt stets
\[
y(t)z(t)=e^{-t^2}e^{t^2}=1.
\]
Somit folgt
\[
g(\gamma(0))
=
g\!\left(\frac{\pi}{2},1,1\right)
=
\frac{\pi}{2}+3
\]
und ebenso
\[
g(\gamma(1))
=
g\!\left(\frac{\pi}{2},e^{-1},e\right)
=
\frac{\pi}{2}+3.
\]
Also ist
\[
\int_\gamma H\cdot d\vec s=0.
\]

Nun berechnen wir
\[
\int_\gamma G\cdot d\vec s.
\]
Es ist \(G(x,y,z)=(0,z,0)\), also
\[
G(\gamma(t))=(0,e^{t^2},0).
\]
Ferner gilt
\[
\gamma'(t)
=
\left(
-50\pi^2\sin(100\pi t),\,
-2t e^{-t^2},\,
2t e^{t^2}
\right).
\]
Damit ergibt sich
\[
G(\gamma(t))\cdot \gamma'(t)
=
e^{t^2}\left(-2t e^{-t^2}\right)
=
-2t.
\]
Folglich ist
\[
\int_\gamma G\cdot d\vec s
=
\int_0^1 (-2t)\,dt
=
\left[-t^2\right]_0^1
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
\boxed{\displaystyle \int_\gamma F(s)\cdot d\vec s=3}
\]
