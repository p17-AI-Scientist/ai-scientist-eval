

Gegeben sind zwei unabhängige Zufallsvariablen $Y \sim \text{Exp}(\lambda)$ und $Z \sim \text{Exp}(\mu)$ mit den Parametern $\lambda, \mu > 0$. Gesucht ist $P(Z > Y)$.

Wir berechnen die Wahrscheinlichkeit durch Integration über die Dichte von $Y$ (Satz von der totalen Wahrscheinlichkeit für stetige Variablen):
$$
P(Z > Y) = \int_0^\infty P(Z > y \mid Y = y) \, f_Y(y) \, dy.
$$
Aufgrund der Unabhängigkeit von $Y$ und $Z$ gilt $P(Z > y \mid Y = y) = P(Z > y)$. Die Überlebensfunktion einer exponentialverteilten Zufallsvariablen ist $P(Z > y) = e^{-\mu y}$ für $y \ge 0$. Die Dichtefunktion von $Y$ lautet $f_Y(y) = \lambda e^{-\lambda y}$ für $y \ge 0$.

Einsetzen in das Integral ergibt:
$$
P(Z > Y) = \int_0^\infty e^{-\mu y} \cdot \lambda e^{-\lambda y} \, dy = \lambda \int_0^\infty e^{-(\lambda + \mu)y} \, dy.
$$
Da $\lambda + \mu > 0$, ist das Integral konvergent. Wir bestimmen die Stammfunktion und werten die Grenzen aus:
$$
\int_0^\infty e^{-(\lambda + \mu)y} \, dy = \left[ -\frac{1}{\lambda + \mu} e^{-(\lambda + \mu)y} \right]_0^\infty = 0 - \left( -\frac{1}{\lambda + \mu} \right) = \frac{1}{\lambda + \mu}.
$$
Multiplikation mit $\lambda$ liefert das Endergebnis:
$$
P(Z > Y) = \frac{\lambda}{\lambda + \mu}.
$$

Die Wahrscheinlichkeit, dass die zweite Sonde eine längere Lebensdauer hat als die erste, beträgt also exakt $\dfrac{\lambda}{\lambda + \mu}$. (Mit $\lambda = -\log(0.95)$ lässt sich das Ergebnis gegebenenfalls numerisch auswerten, die symbolische Form ist jedoch vollständig und ausreichend.)