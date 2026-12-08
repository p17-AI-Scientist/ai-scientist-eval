Für \(0\le l\le m\le 1\) betrachten wir die gemeinsame Verteilungsfunktion
\[
F_{L,M}(l,m)=P(L\le l,\; M\le m).
\]
Es gilt
\[
\{M\le m\}=\{U_1,U_2,U_3\le m\}
\]
und
\[
\{L>l,\; M\le m\}=\{l<U_1,U_2,U_3\le m\}.
\]
Daher
\[
F_{L,M}(l,m)
=P(M\le m)-P(L>l,\;M\le m).
\]
Wegen der Unabhängigkeit und Gleichverteilung der \(U_i\) folgt
\[
P(M\le m)=m^3
\]
und
\[
P(L>l,\;M\le m)=P(l<U_1\le m)^3=(m-l)^3
\]
für \(0\le l\le m\le 1\). Somit ist
\[
F_{L,M}(l,m)=m^3-(m-l)^3.
\]
Die gemeinsame Dichte erhalten wir durch zweifache partielle Ableitung:
\[
f_{L,M}(l,m)
=\frac{\partial^2}{\partial l\,\partial m}F_{L,M}(l,m).
\]
Zunächst ist
\[
\frac{\partial}{\partial l}F_{L,M}(l,m)
=3(m-l)^2,
\]
also
\[
\frac{\partial^2}{\partial l\,\partial m}F_{L,M}(l,m)
=6(m-l).
\]
Somit gilt
\[
\boxed{
f_{L,M}(l,m)=
\begin{cases}
6(m-l), & 0\le l\le m\le 1,\\[2mm]
0, & \text{sonst}.
\end{cases}}
\]
Der Träger ist also \(0\le l\le m\le 1\).
