Für \(0\le l\le m\le 1\) gilt gemäß Teil B
\[
f_{L,M}(l,m)=6(m-l),
\]
und gemäß Teil A ist die Randdichte von \(M\)
\[
f_M(m)=3m^2,\qquad 0\le m\le 1.
\]
Die bedingte Dichte von \(L\) gegeben \(M=m\) ist daher für \(m\in(0,1]\) definiert durch
\[
f_{L\mid M}(l\mid m)
=\frac{f_{L,M}(l,m)}{f_M(m)}
=\frac{6(m-l)}{3m^2}
=\frac{2(m-l)}{m^2},
\]
für \(0\le l\le m\), und \(0\) sonst. Also
\[
\boxed{
f_{L\mid M}(l\mid m)=
\begin{cases}
\dfrac{2(m-l)}{m^2}, & 0\le l\le m\le 1,\quad m>0,\\[3mm]
0, & \text{sonst}.
\end{cases}}
\]
Für \(m=0\) ist \(M=0\) ein Ereignis vom Wahrscheinlichkeitsmass \(0\), sodass die bedingte Dichte dort nicht benötigt wird; für jedes feste \(m\in(0,1]\) ist dies eine gültige Dichte auf \([0,m]\), denn
\[
\int_0^m \frac{2(m-l)}{m^2}\,dl
=\frac{1}{m^2}\left[2ml-l^2\right]_{0}^{m}
=\frac{1}{m^2}(2m^2-m^2)=1.
\]
Somit ist die bedingte Wahrscheinlichkeitsdichte von \(L\) gegeben \(M=m\):
\[
\boxed{
f_{L\mid M}(l\mid m)=\frac{2(m-l)}{m^2},\qquad 0\le l\le m\le 1,\; m>0.
}
\]
