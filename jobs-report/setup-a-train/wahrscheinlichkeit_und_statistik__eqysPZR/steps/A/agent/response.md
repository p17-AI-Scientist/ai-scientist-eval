

### Lösung zu Frage A

Seien $U_1, U_2, U_3 \overset{\text{i.i.d.}}{\sim} \text{Uniform}([0,1])$. Wir betrachten $M = \max(U_1, U_2, U_3)$.

**1. Bestimmung der Verteilungsfunktion $F_M(x)$**

Die Verteilungsfunktion ist definiert als $F_M(x) = P(M \leq x)$ für $x \in \mathbb{R}$.
Die Ereignisse $\{M \leq x\}$ und $\{U_1 \leq x, U_2 \leq x, U_3 \leq x\}$ sind identisch, da das Maximum genau dann kleiner oder gleich $x$ ist, wenn jedes einzelne $U_i$ kleiner oder gleich $x$ ist. Aufgrund der Unabhängigkeit der $U_i$ gilt:
\[
F_M(x) = P(U_1 \leq x) \cdot P(U_2 \leq x) \cdot P(U_3 \leq x) = \bigl(F_U(x)\bigr)^3,
\]
wobei $F_U$ die Verteilungsfunktion der gleichverteilten Zufallsvariablen auf $[0,1]$ ist:
\[
F_U(x) = \begin{cases}
0 & x < 0, \\
x & 0 \leq x \leq 1, \\
1 & x > 1.
\end{cases}
\]
Einsetzen liefert die Verteilungsfunktion von $M$:
\[
F_M(x) = \begin{cases}
0 & x < 0, \\
x^3 & 0 \leq x \leq 1, \\
1 & x > 1.
\end{cases}
\]

**2. Bestimmung der Dichtefunktion $f_M(x)$**

Die Wahrscheinlichkeitsdichtefunktion $f_M(x)$ erhält man durch Ableiten der CDF nach $x$ (fast überall):
\[
f_M(x) = \frac{d}{dx} F_M(x) = \begin{cases}
\frac{d}{dx} 0 = 0 & x < 0, \\
\frac{d}{dx} x^3 = 3x^2 & 0 < x < 1, \\
\frac{d}{dx} 1 = 0 & x > 1.
\end{cases}
\]
Unter Berücksichtigung des Trägers ergibt sich schließlich die gesuchte Dichte:
\[
f_M(x) = \begin{cases}
3x^2 & x \in [0, 1], \\
0 & \text{sonst}.
\end{cases}
\]
Alternativ lässt sich dies kompakt als $f_M(x) = 3x^2 \cdot \mathbb{1}_{[0,1]}(x)$ schreiben.