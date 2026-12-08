

Wir berechnen die Wahrscheinlichkeit, dass die Lebensdauer der zweiten Sonde $Z$ größer ist als die der ersten Sonde $Y$. Gesucht ist also $P(Z > Y)$.

Da $Y$ und $Z$ unabhängige, exponentially verteilte Zufallsvariablen mit den Parametern $\lambda$ bzw. $\mu$ sind, können wir die Dichte von $Y$ nutzen, um die Wahrscheinlichkeit durch Integration zu berechnen.
Die Dichtefunktion von $Y$ ist $f_Y(y) = \lambda e^{-\lambda y}$ für $y \ge 0$.
Die Überlebensfunktion (Survival-Funktion) von $Z$ ist $P(Z > y) = e^{-\mu y}$ für $y \ge 0$.

Unter Verwendung der Unabhängigkeit gilt:
$$P(Z > Y) = \int_0^\infty P(Z > y \mid Y = y) f_Y(y) \, dy = \int_0^\infty P(Z > y) f_Y(y) \, dy.$$

Einsetzen der Ausdrücke für $P(Z > y)$ und $f_Y(y)$ ergibt:
$$P(Z > Y) = \int_0^\infty e^{-\mu y} \cdot \lambda e^{-\lambda y} \, dy = \lambda \int_0^\infty e^{-(\lambda + \mu) y} \, dy.$$

Unter der Annahme, dass $\lambda + \mu > 0$, können wir das Integral auswerten:
$$\int_0^\infty e^{-(\lambda + \mu) y} \, dy = \left[ \frac{-1}{\lambda + \mu} e^{-(\lambda + \mu) y} \right]_0^\infty = 0 - \left( \frac{-1}{\lambda + \mu} \right) = \frac{1}{\lambda + \mu}.$$

Somit folgt für die gesuchte Wahrscheinlichkeit:
$$P(Z > Y) = \lambda \cdot \frac{1}{\lambda + \mu} = \frac{\lambda}{\lambda + \mu}.$$

Mit dem in der Aufgabenstellung gegebenen Parameter $\lambda = -\log(0.95)$ beträgt die Wahrscheinlichkeit exakt $\frac{-\log(0.95)}{-\log(0.95) + \mu}$.