Für \(0<m<1\) ist die Randdichte von \(M\)
\[
f_M(m)=3m^2.
\]
Die gemeinsame Dichte von \(L\) und \(M\) ist
\[
f_{L,M}(l,m)=6(m-l),\qquad 0<l<m<1,
\]
und \(0\) sonst. Damit ist die bedingte Dichte von \(L\) gegeben \(M=m\) für \(0<m<1\)
\[
f_{L\mid M}(l\mid m)
=\frac{f_{L,M}(l,m)}{f_M(m)}
=\frac{6(m-l)}{3m^2}
=\frac{2(m-l)}{m^2},
\qquad 0<l<m.
\]
Für \(l\notin(0,m)\) ist sie \(0\). Also
\[
\boxed{
f_{L\mid M}(l\mid m)=
\begin{cases}
\dfrac{2(m-l)}{m^2}, & 0<l<m,\\[6pt]
0, & \text{sonst},
\end{cases}
\qquad 0<m<1.}
\]
Das ist die Dichte der Verteilung von \(L\) unter der Bedingung \(M=m\). Sie ist für jedes feste \(m\in(0,1)\) auf \((0,m)\) normiert, denn
\[
\int_0^m \frac{2(m-l)}{m^2}\,dl
=\frac{2}{m^2}\left[ml-\frac{l^2}{2}\right]_{0}^{m}
=\frac{2}{m^2}\left(m^2-\frac{m^2}{2}\right)
=1.
\]
