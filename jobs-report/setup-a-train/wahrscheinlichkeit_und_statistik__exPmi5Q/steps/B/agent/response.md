

Gesucht ist die bedingte Wahrscheinlichkeit, dass die Sonde insgesamt mehr als 30 Minuten überlebt, gegeben sie hat bereits mehr als 20 Minuten überlebt:
$$
P(Y > 30 \mid Y > 20).
$$
Nach der Definition der bedingten Wahrscheinlichkeit gilt für $P(Y > 20) > 0$:
$$
P(Y > 30 \mid Y > 20) = \frac{P(\{Y > 30\} \cap \{Y > 20\})}{P(Y > 20)} = \frac{P(Y > 30)}{P(Y > 20)}.
$$
Da $Y \sim \text{Exp}(\lambda)$, ist die Überlebensfunktion $P(Y > y) = e^{-\lambda y}$. Setzen wir dies ein, so erhalten wir:
$$
P(Y > 30 \mid Y > 20) = \frac{e^{-30\lambda}}{e^{-20\lambda}} = e^{-10\lambda}.
$$
Aus der Aufgabenstellung wissen wir, dass $\lambda = -\log(0.95)$, woraus direkt $e^{-\lambda} = 0.95$ folgt. Daher lässt sich das Ergebnis vereinfachen zu:
$$
e^{-10\lambda} = (e^{-\lambda})^{10} = 0.95^{10}.
$$
Alternativ lässt sich dies direkt aus der **Gedächtnislosigkeit** der Exponentialverteilung ablesen:
$$
P(Y > s + t \mid Y > s) = P(Y > t).
$$
Mit $s = 20$ und $t = 10$ ergibt sich sofort $P(Y > 10) = 0.95^{10}$.

Die Wahrscheinlichkeit beträgt somit exakt $0.95^{10}$ (ca. $59.87\%$).