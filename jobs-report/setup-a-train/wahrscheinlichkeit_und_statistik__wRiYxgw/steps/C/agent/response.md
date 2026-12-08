

\textbf{Beweis der Äquivalenz}

Sei $Y$ eine Zufallsvariable mit Werten in $\mathbb{R}_+$ und stetiger Wahrscheinlichkeitsdichte $f_Y$. Wir definieren die Überlebensfunktion $S(t) := P(Y > t)$ für $t \geq 0$. Da $f_Y$ stetig ist, ist auch $S$ auf $[0, \infty)$ stetig. Zudem gilt $S(0) = P(Y > 0) = 1$, da die Existenz einer Dichte auf $\mathbb{R}_+$ impliziert, dass $P(Y=0)=0$.

\subsection*{Richtung $\Rightarrow$:}
Sei $Y \sim \text{Exp}(p)$ mit $p > 0$. Dann gilt für die Überlebensfunktion $S(t) = e^{-pt}$ für alle $t \geq 0$. Für beliebige $s, t \geq 0$ folgt unter Ausnutzung der Stetigkeit von $S$ (insbesondere $S(t) > 0$):
\[
P(Y > s + t \mid Y > t) = \frac{P(Y > s + t)}{P(Y > t)} = \frac{e^{-p(s+t)}}{e^{-pt}} = e^{-ps} = P(Y > s).
\]
Die angegebene Eigenschaft ist also erfüllt.

\subsection*{Richtung $\Leftarrow$:}
Es gelte $P(Y > s) = P(Y > s + t \mid Y > t)$ für alle $s, t \geq 0$. Unter Verwendung von $S(t)$ lässt sich dies umformen zu
\[
S(s) = \frac{S(s+t)}{S(t)} \quad \text{für alle } t \geq 0 \text{ mit } S(t) > 0,
\]
bzw. äquivalent zur multiplikativen Cauchy-Funktionalgleichung
\[
S(s+t) = S(s)S(t).
\]
Da $S(0) = 1$ und $S$ stetig ist, existiert ein $\delta > 0$, sodass $S(t) > 0$ für alle $t \in [0, \delta)$. Für ein beliebiges $t \geq 0$ wählt man ein $n \in \mathbb{N}$ so groß, dass $t/n < \delta$ gilt. Dann ist $S(t/n) > 0$ und durch wiederholte Anwendung der Funktionalgleichung folgt
\[
S(t) = S\left(n \cdot \frac{t}{n}\right) = \left[S\left(\frac{t}{n}\right)\right]^n > 0.
\]
Somit ist $S(t) > 0$ für alle $t \geq 0$, und die Gleichung $S(s+t) = S(s)S(t)$ gilt für alle $s, t \geq 0$.

Da $S$ als Überlebensfunktion monoton fallend und auf ganz $\mathbb{R}_+$ stetig ist, handelt es sich bei der Gleichung um die exponentielle Form der Cauchy-Funktionalgleichung. Die einzigen nicht-trivialen stetigen Lösungen sind von der Gestalt
\[
S(t) = e^{-pt} \quad \text{für ein } p \in \mathbb{R}.
\]
Aus $0 \leq S(t) \leq 1$ und $S(0)=1$ folgt zwingend $p \geq 0$. Wäre $p = 0$, so würde $S(t) \equiv 1$ gelten, was im Widerspruch zur Existenz einer integrablen Wahrscheinlichkeitsdichte auf $\mathbb{R}_+$ steht. Es muss also $p > 0$ gelten.

Daraus ergibt sich für die Verteilungsfunktion $F_Y(t) = 1 - S(t) = 1 - e^{-pt}$ und durch Ableitung für die Dichte
\[
f_Y(t) = \frac{\mathrm{d}}{\mathrm{d}t} F_Y(t) = p \, e^{-pt} \quad \text{für } t \geq 0.
\]
Dies ist exakt die Dichtefunktion einer $\text{Exp}(p)$-verteilten Zufallsvariablen. Damit ist die Äquivalenz gezeigt.