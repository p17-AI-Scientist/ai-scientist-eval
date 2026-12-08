

Gesucht ist die bedingte Wahrscheinlichkeit, dass die Sonde bis Minute $30$ überlebt, gegeben sie hat bereits $20$ Minuten überlebt:
$$ P(Y > 30 \mid Y > 20). $$

Nach der Definition der bedingten Wahrscheinlichkeit gilt:
$$ P(Y > 30 \mid Y > 20) = \frac{P(Y > 30 \cap Y > 20)}{P(Y > 20)} = \frac{P(Y > 30)}{P(Y > 20)}. $$

Für $Y \sim \text{Exp}(\lambda)$ ist die Überlebensfunktion gegeben durch $P(Y > t) = e^{-\lambda t}$ für $t \geq 0$. Einsetzen liefert:
$$ \frac{e^{-\lambda \cdot 30}}{e^{-\lambda \cdot 20}} = e^{-\lambda (30 - 20)} = e^{-\lambda \cdot 10}. $$

Dies entspricht exakt $P(Y > 10)$. Dies ist eine direkte Konsequenz der **Gedächtnislosigkeit** (Memoryless Property) der Exponentialverteilung, die besagt, dass die bereits vergangene Überlebenszeit keinen Einfluss auf die Verteilung der noch zu erwartenden Lebensdauer hat:
$$ P(Y > t + s \mid Y > s) = P(Y > t) \quad \forall\, s,t \geq 0. $$

Mit $\lambda = -\ln(0{,}95)$ folgt:
$$ e^{-\lambda \cdot 10} = e^{\ln(0{,}95) \cdot 10} = 0{,}95^{10} \approx 0{,}5987. $$

**Antwort:** Die Wahrscheinlichkeit beträgt exakt $0{,}95^{10} \approx 59{,}87\,\%$.