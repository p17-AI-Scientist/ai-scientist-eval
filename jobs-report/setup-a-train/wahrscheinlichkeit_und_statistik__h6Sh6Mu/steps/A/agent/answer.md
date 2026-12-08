Für $t\in\mathbb{R}$ gilt für die Verteilungsfunktion von $M=\max(U_1,U_2,U_3)$:
\[
F_M(t)=\mathbb{P}(M\le t)
=\mathbb{P}(U_1\le t,\,U_2\le t,\,U_3\le t).
\]
Da $U_1,U_2,U_3$ unabhängig und identisch $\mathrm{Uni}([0,1])$-verteilt sind, folgt
\[
F_M(t)=
\begin{cases}
0, & t<0,\\
t^3, & 0\le t\le 1,\\
1, & t>1.
\end{cases}
\]
Die Wahrscheinlichkeitsdichte ist die Ableitung der Verteilungsfunktion, also
\[
f_M(t)=F_M'(t)=3t^2
\]
für $t\in[0,1]$, und $f_M(t)=0$ sonst. Somit ist die Dichte von $M$
\[
\boxed{
f_M(t)=
\begin{cases}
3t^2, & 0\le t\le 1,\\
0, & \text{sonst}.
\end{cases}}
\]
