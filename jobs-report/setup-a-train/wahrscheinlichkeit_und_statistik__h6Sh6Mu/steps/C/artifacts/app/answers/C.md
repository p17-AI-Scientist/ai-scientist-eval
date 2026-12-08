Für $0<m\le 1$ und $0\le \ell\le m$ ist die gemeinsame Dichte von $L$ und $M$ gegeben durch
\[
f_{L,M}(\ell,m)=6(m-\ell),
\]
und die Randdichte von $M$ ist
\[
f_M(m)=3m^2.
\]
Damit erhalten wir die bedingte Dichte von $L$ gegeben $M=m$ als
\[
f_{L\mid M}(\ell\mid m)
=\frac{f_{L,M}(\ell,m)}{f_M(m)}
=\frac{6(m-\ell)}{3m^2}
=\frac{2(m-\ell)}{m^2},
\qquad 0\le \ell\le m.
\]
Für $\ell\notin[0,m]$ ist die bedingte Dichte null. Also
\[
\boxed{
f_{L\mid M}(\ell\mid m)=
\begin{cases}
\displaystyle \frac{2(m-\ell)}{m^2}, & 0\le \ell\le m,\\[2mm]
0, & \text{sonst},
\end{cases}
\qquad 0<m\le 1.}
\]
Der Fall $m=0$ hat unter der Verteilung von $M$ Wahrscheinlichkeit null und ist für die bedingte Dichte daher unerheblich.
