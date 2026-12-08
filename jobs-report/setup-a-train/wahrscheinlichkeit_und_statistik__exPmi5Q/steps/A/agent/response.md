

Die Zufallsvariable $Y$ folgt einer Exponentialverteilung mit Parameter $\lambda = -\log(0.95)$. Die Überlebenswahrscheinlichkeit (Survival Function) für eine exponentialverteilte Zufallsvariable $Y \sim \text{Exp}(\lambda)$ ist für $y \ge 0$ gegeben durch:
$$
P(Y > y) = e^{-\lambda y}.
$$

Wir suchen die Wahrscheinlichkeit, dass die Sonde mehr als 10 Minuten überlebt, also $P(Y > 10)$. Durch Einsetzen von $y = 10$ und $\lambda = -\log(0.95)$ erhalten wir:
$$
P(Y > 10) = e^{-(-\log(0.95)) \cdot 10} = e^{10 \log(0.95)}.
$$

Mithilfe der Potenzregel für Logarithmen $a \log(b) = \log(b^a)$ und der Eigenschaft $e^{\log(x)} = x$ (wobei $\log$ hier den natürlichen Logarithmus bezeichnet) lässt sich der Ausdruck exakt vereinfachen:
$$
P(Y > 10) = e^{\log(0.95^{10})} = 0.95^{10}.
$$

Der exakte Wert der Wahrscheinlichkeit ist $0.95^{10}$. Numerisch ergibt dies:
$$
0.95^{10} \approx 0.5987.
$$

Die Sonde überlebt also mit einer Wahrscheinlichkeit von $0.95^{10}$ (bzw. ca. $59.87\%$) mehr als 10 Minuten.