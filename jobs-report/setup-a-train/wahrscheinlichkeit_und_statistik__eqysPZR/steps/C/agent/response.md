

### Lösung zu Frage C

Um die bedingte Wahrscheinlichkeitsdichte $f_{L|M}(x|y)$ von $L$ gegeben $M=y$ zu berechnen, verwenden wir die Standardformel für bedingte Dichten:
\[
f_{L|M}(x|y) = \frac{f_{L,M}(x,y)}{f_M(y)},
\]
wobei $f_{L,M}(x,y)$ die gemeinsame Dichte und $f_M(y)$ die Randdichte von $M$ ist.

**1. Einsetzen der Ergebnisse aus den vorherigen Fragen**
Aus der Berechnung in Frage A kennen wir die Randdichte von $M$:
\[
f_M(y) = 3y^2, \quad y \in [0, 1].
\]
Aus der Berechnung in Frage B kennen wir die gemeinsame Dichte von $L$ und $M$:
\[
f_{L,M}(x,y) = 6(y-x), \quad 0 \leq x < y \leq 1.
\]

**2. Berechnung der bedingten Dichte**
Für einen festen Wert $y \in (0, 1]$ ist $L$ im Intervall $[0, y)$ definiert. Für $x$ in diesem Intervall erhalten wir:
\[
f_{L|M}(x|y) = \frac{6(y-x)}{3y^2} = \frac{2(y-x)}{y^2}.
\]
Für $y=0$ ist das Maximum aller Zufallsvariablen $0$, was mit Wahrscheinlichkeit $0$ eintritt; für $y > 1$ ist die Dichte null. Daher betrachten wir den Fall $y \in (0, 1]$.

**3. Endergebnis**
Die bedingte Wahrscheinlichkeitsdichte von $L$ gegeben $M=y$ lautet:
\[
f_{L|M}(x|y) = \begin{cases}
\frac{2(y-x)}{y^2} & \text{für } 0 \leq x < y, \\
0 & \text{sonst}.
\end{cases}
\]
Alternativ kann der Ausdruck auch als $\frac{2}{y} - \frac{2x}{y^2}$ geschrieben werden. Dies beschreibt eine lineare fallende Dichte auf dem Intervall $[0, y]$, die bei $x=0$ den Wert $\frac{2}{y}$ und bei $x=y$ den Wert $0$ annimmt.