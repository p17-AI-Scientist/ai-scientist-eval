

Die Zufallsvariable $Y$ ist exponentialverteilt mit Parameter $\lambda = -\log(0.95)$. Die Überlebenswahrscheinlichkeit (Survival-Funktion) der Exponentialverteilung ist gegeben durch
$$P(Y > t) = e^{-\lambda t}, \quad t \ge 0.$$
Für $t = 10$ ergibt sich somit
$$P(Y > 10) = e^{-\lambda \cdot 10}.$$
Einsetzen von $\lambda = -\log(0.95)$ liefert
$$P(Y > 10) = e^{-(-\log(0.95)) \cdot 10} = e^{10 \log(0.95)} = \left(e^{\log(0.95)}\right)^{10} = 0.95^{10}.$$
Numerisch entspricht dies ungefähr
$$0.95^{10} \approx 0.5987.$$
Die Wahrscheinlichkeit, dass die Sonde mehr als 10 Minuten überlebt, beträgt also exakt $0.95^{10}$ (ca. $59.87\%$).