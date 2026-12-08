Sei \(M=\max(U_1,U_2,U_3)\). Für die Verteilungsfunktion von \(M\) gilt für \(x\in[0,1]\):
\[
F_M(x)=P(M\le x)=P(U_1\le x,\,U_2\le x,\,U_3\le x).
\]
Da \(U_1,U_2,U_3\) unabhängig und identisch auf \([0,1]\) uniform verteilt sind, folgt
\[
F_M(x)=P(U_1\le x)P(U_2\le x)P(U_3\le x)=x^3.
\]
Allgemein ist daher
\[
F_M(x)=
\begin{cases}
0, & x<0,\\
x^3, & 0\le x\le 1,\\
1, & x>1.
\end{cases}
\]
Die Dichte ist die Ableitung der Verteilungsfunktion. Für \(0<x<1\) gilt
\[
f_M(x)=F_M'(x)=\frac{d}{dx}x^3=3x^2.
\]
Außerhalb des Intervalls \([0,1]\) ist die Dichte \(0\). Somit ist die Wahrscheinlichkeitsdichte von \(M\):
\[
\boxed{
f_M(x)=
\begin{cases}
3x^2, & 0\le x\le 1,\\[2mm]
0, & \text{sonst}.
\end{cases}}
\]
An den Randpunkten \(0\) und \(1\) kann der Wert der Dichte beliebig gesetzt werden, da einzelne Punkte für die Integration keine Rolle spielen.
