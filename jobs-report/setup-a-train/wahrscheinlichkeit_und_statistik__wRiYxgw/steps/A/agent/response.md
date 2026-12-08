

Gegeben ist die Lebensdauer $Y \sim \text{Exp}(\lambda)$ mit $\lambda = -\ln(0{,}95)$. 

Die Überlebensfunktion (Survival Function) einer exponentialverteilten Zufallsvariablen mit Parametrierung $f_Y(t) = \lambda e^{-\lambda t}$ lautet für $t \geq 0$:
$$ P(Y > t) = e^{-\lambda t}. $$

Gesucht ist die Wahrscheinlichkeit $P(Y > 10)$. Durch Einsetzen von $t = 10$ und $\lambda = -\ln(0{,}95)$ erhalten wir:
$$ P(Y > 10) = e^{-(-\ln(0{,}95)) \cdot 10} = e^{10 \ln(0{,}95)}. $$

Unter Verwendung der Logarithmusregel $a \ln(x) = \ln(x^a)$ sowie der Inverseigenschaft $e^{\ln(x)} = x$ folgt:
$$ e^{10 \ln(0{,}95)} = e^{\ln(0{,}95^{10})} = 0{,}95^{10}. $$

Numerisch ergibt sich:
$$ 0{,}95^{10} \approx 0{,}5987. $$

\textbf{Antwort:} Die Wahrscheinlichkeit, dass die Sonde mehr als 10 Minuten überlebt, beträgt exakt $0{,}95^{10}$ bzw. ungefähr $59{,}87\,\%$.