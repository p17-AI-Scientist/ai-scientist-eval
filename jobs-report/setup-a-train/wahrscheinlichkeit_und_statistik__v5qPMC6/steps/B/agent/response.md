

Die gesuchte bedingte Wahrscheinlichkeit lautet:
$$P(Y > 30 \mid Y > 20).$$
Nach der Definition der bedingten Wahrscheinlichkeit gilt:
$$P(Y > 30 \mid Y > 20) = \frac{P(Y > 30 \cap Y > 20)}{P(Y > 20)} = \frac{P(Y > 30)}{P(Y > 20)}.$$
Da $Y$ exponentialverteilt mit dem Parameter $\lambda = -\log(0.95)$ ist, folgt für die Überlebenswahrscheinlichkeit $P(Y > t) = e^{-\lambda t}$. Damit ergibt sich:
$$\frac{e^{-30\lambda}}{e^{-20\lambda}} = e^{-10\lambda}.$$
Einsetzen von $\lambda$ liefert:
$$e^{-10(-\log(0.95))} = e^{10\log(0.95)} = \left(e^{\log(0.95)}\right)^{10} = 0.95^{10} \approx 0.5987.$$

Alternativ kann die Rechnung kurz durch die **Gedenklosigkeit (memoryless property)** der Exponentialverteilung begründet werden. Für $s, t \ge 0$ gilt stets:
$$P(Y > s + t \mid Y > s) = P(Y > t).$$
Setzt man $s = 20$ und $t = 10$, so folgt direkt:
$$P(Y > 30 \mid Y > 20) = P(Y > 10) = 0.95^{10}.$$
Die Wahrscheinlichkeit, dass die Sonde nochmals 10 Minuten überlebt, beträgt somit exakt $0.95^{10}$ (ca. $59.87\%$).