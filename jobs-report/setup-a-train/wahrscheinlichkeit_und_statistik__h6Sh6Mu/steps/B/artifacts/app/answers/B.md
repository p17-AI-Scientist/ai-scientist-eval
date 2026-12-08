Für $0\le x\le y\le 1$ betrachten wir
\[
G(x,y)=\mathbb{P}(L>x,\; M\le y).
\]
Das Ereignis $\{L>x,\; M\le y\}$ bedeutet gerade, dass alle drei Zufallsvariablen in $(x,y]$ liegen. Wegen der Unabhängigkeit und der Gleichverteilung auf $[0,1]$ gilt daher
\[
G(x,y)=\mathbb{P}(x<U_1\le y)\mathbb{P}(x<U_2\le y)\mathbb{P}(x<U_3\le y)
=(y-x)^3.
\]
Andererseits ist
\[
G(x,y)=\mathbb{P}(M\le y)-\mathbb{P}(L\le x,\; M\le y).
\]
Da $M=\max(U_1,U_2,U_3)$ die Verteilungsfunktion $F_M(y)=y^3$ für $0\le y\le1$ besitzt, folgt für die gemeinsame Verteilungsfunktion von $L$ und $M$:
\[
F_{L,M}(x,y)=\mathbb{P}(L\le x,\; M\le y)
=y^3-(y-x)^3,
\qquad 0\le x\le y\le1.
\]
Die gemeinsame Dichte ergibt sich durch Differentiation:
\[
f_{L,M}(x,y)
=\frac{\partial^2}{\partial x\,\partial y}F_{L,M}(x,y)
=\frac{\partial}{\partial x}\left(3(y-x)^2\right)
=6(y-x).
\]
Somit gilt
\[
\boxed{
f_{L,M}(x,y)=
\begin{cases}
6(y-x), & 0\le x\le y\le 1,\\[2mm]
0, & \text{sonst}.
\end{cases}}
\]
Da die Randmengen $\{x=y\}$ bzw. $\{x=0\}$ oder $\{y=1\}$ das Lebesgue-Maß null haben, ist die Wahl der $\le$- bzw. $<$-Zeichen an den Rändern für die Dichte unerheblich.
