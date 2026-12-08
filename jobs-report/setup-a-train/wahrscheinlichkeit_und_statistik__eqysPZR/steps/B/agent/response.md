

### Lösung zu Frage B

Seien $U_1, U_2, U_3 \overset{\text{i.i.d.}}{\sim} \text{Uniform}([0,1])$ mit $L = \min(U_1,U_2,U_3)$ und $M = \max(U_1,U_2,U_3)$. Wir bestimmen die gemeinsame Wahrscheinlichkeitsdichte $f_{L,M}(x,y)$.

**1. Analyse des Trägers**
Da das Minimum stets kleiner oder gleich dem Maximum ist, gilt $L \leq M$ fast sicher. Daher muss die Dichte außerhalb der Menge $\{(x,y) \in \mathbb{R}^2 : 0 \leq x < y \leq 1\}$ identisch null sein. Wir beschränken uns auf die Berechnung im Inneren dieses Trägers.

**2. Bestimmung der gemeinsamen Verteilungsfunktion**
Sei $F_{L,M}(x,y) = P(L \leq x, M \leq y)$ für $0 \leq x < y \leq 1$. Das Ereignis $\{M \leq y\}$ kann disjunkt in zwei Teilmengen zerlegt werden:
\[
\{M \leq y\} = \{L \leq x, M \leq y\} \;\cup\; \{L > x, M \leq y\}.
\]
Daraus folgt:
\[
F_{L,M}(x,y) = P(M \leq y) - P(L > x, M \leq y).
\]
Wegen der Unabhängigkeit und Identität der $U_i$ gilt für die Verteilungsfunktion von $M$:
\[
P(M \leq y) = P(U_1 \leq y, U_2 \leq y, U_3 \leq y) = \bigl(F_U(y)\bigr)^3 = y^3, \quad y \in [0,1].
\]
Das Ereignis $\{L > x, M \leq y\}$ ist äquivalent dazu, dass *alle* $U_i$ strikt größer als $x$ und kleiner oder gleich $y$ sind:
\[
\{L > x, M \leq y\} = \{x < U_1 \leq y, \; x < U_2 \leq y, \; x < U_3 \leq y\}.
\]
Aufgrund der Unabhängigkeit erhalten wir:
\[
P(L > x, M \leq y) = \bigl(P(x < U_1 \leq y)\bigr)^3 = \bigl(F_U(y) - F_U(x)\bigr)^3 = (y - x)^3.
\]
Zusammen ergibt dies die gemeinsame Verteilungsfunktion im relevanten Bereich:
\[
F_{L,M}(x,y) = y^3 - (y - x)^3, \quad 0 \leq x < y \leq 1.
\]

**3. Ableitung zur Dichtefunktion**
Die gemeinsame Wahrscheinlichkeitsdichte $f_{L,M}(x,y)$ erhält man durch zweimalige partielle Differentiation von $F_{L,M}(x,y)$:
\[
f_{L,M}(x,y) = \frac{\partial^2}{\partial x \, \partial y} F_{L,M}(x,y).
\]
Zuerst leiten wir nach $y$ ab:
\[
\frac{\partial}{\partial y} F_{L,M}(x,y) = 3y^2 - 3(y - x)^2.
\]
Anschließend differenzieren wir das Ergebnis nach $x$:
\[
f_{L,M}(x,y) = \frac{\partial}{\partial x} \Bigl( 3y^2 - 3(y - x)^2 \Bigr) = 0 - 3 \cdot 2(y - x) \cdot (-1) = 6(y - x).
\]
Für $0 \leq x < y \leq 1$ gilt somit $f_{L,M}(x,y) = 6(y - x)$. Außerhalb dieses Bereichs ist die Dichte per Definition null.

**4. Endergebnis**
Die gemeinsame Wahrscheinlichkeitsdichte von $L$ und $M$ lautet:
\[
f_{L,M}(x,y) = \begin{cases}
6(y - x) & \text{für } 0 \leq x < y \leq 1, \\
0 & \text{sonst}.
\end{cases}
\]

*(Kontrolle der Normierung: $\int_0^1 \int_0^y 6(y-x) \, dx \, dy = \int_0^1 3y^2 \, dy = 1$. Die Dichte ist korrekt normiert.)*