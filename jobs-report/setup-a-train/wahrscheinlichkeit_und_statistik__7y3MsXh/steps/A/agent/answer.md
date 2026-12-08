Für \(t\in[0,1]\) gilt
\[
F_M(t)=\mathbb P(M\le t)
=\mathbb P(U_1\le t,\; U_2\le t,\; U_3\le t).
\]
Da \(U_1,U_2,U_3\) unabhängig und identisch \(\mathrm{Uni}([0,1])\)-verteilt sind, folgt
\[
F_M(t)=\mathbb P(U_1\le t)^3=t^3.
\]
Außerdem ist \(F_M(t)=0\) für \(t<0\) und \(F_M(t)=1\) für \(t>1\). Die Dichte ergibt sich durch Ableiten der Verteilungsfunktion:
\[
f_M(t)=F_M'(t)=3t^2,\qquad 0<t<1,
\]
und \(f_M(t)=0\) sonst. Also ist
\[
\boxed{
f_M(t)=
\begin{cases}
3t^2, & 0<t<1,\\
0, & \text{sonst}.
\end{cases}}
\]
