Für \(0\le l<m\le 1\) betrachten wir die gemeinsame Verteilungsfunktion
\[
F_{L,M}(l,m)=\mathbb P(L\le l,\; M\le m).
\]
Es gilt
\[
\mathbb P(L>l,\; M\le m)
=\mathbb P(l<U_1\le m,\; l<U_2\le m,\; l<U_3\le m)
=(m-l)^3,
\]
da alle drei \(U_i\) unabhängig und uniform auf \([0,1]\) verteilt sind. Andererseits ist
\[
\mathbb P(L>l,\; M\le m)
=\mathbb P(M\le m)-\mathbb P(L\le l,\; M\le m)
=m^3-F_{L,M}(l,m).
\]
Somit folgt für \(0\le l<m\le1\)
\[
F_{L,M}(l,m)=m^3-(m-l)^3.
\]
Die gemeinsame Dichte ergibt sich durch zweifaches Ableiten:
\[
f_{L,M}(l,m)
=\frac{\partial^2}{\partial l\,\partial m}F_{L,M}(l,m).
\]
Zunächst ist
\[
\frac{\partial}{\partial m}F_{L,M}(l,m)
=3m^2-3(m-l)^2\cdot 1.
\]
Dann
\[
\frac{\partial}{\partial l}\left(3m^2-3(m-l)^2\right)
=6(m-l).
\]
Also gilt
\[
\boxed{
f_{L,M}(l,m)=
\begin{cases}
6(m-l), & 0<l<m<1,\\
0, & \text{sonst}.
\end{cases}}
\]
Außerhalb des Bereichs \(0<l<m<1\) ist die Dichte \(0\), da dort \(L\le M\) verletzt ist bzw. die Variablen außerhalb von \([0,1]\) liegen.
