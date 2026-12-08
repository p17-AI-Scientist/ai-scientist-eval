

# P-Wert

Der P-Wert ist definiert als die kleinste Signifikanzschwelle $\alpha$, bei welcher die Nullhypothese auf der Basis der beobachteten Daten verworfen würde. Formell ist er die Wahrscheinlichkeit unter der Nullhypothese, eine Teststatistik zu erhalten, die so extrem oder extremer ist als der beobachtete Wert, in Richtung der Alternativhypothese.

Da in der Alternativhypothese ($H_A: p > 1/6$) ein Überschuss an Sechsen erwartet wird, sind extreme Werte große Werte der Teststatistik $T$. Der beobachtete Wert ist $t_{\text{obs}} = 4$.

Der P-Wert berechnet sich somit als die rechte Schwanzwahrscheinlichkeit der Binomialverteilung unter $H_0$:

$$ \text{P-Wert} = P_{H_0}(T \geq 4). $$

Unter Verwendung der Verteilungsfunktion $F(k) = P_{H_0}(T \leq k)$ aus Tabelle 1 lässt sich dies umschreiben als:

$$ P_{H_0}(T \geq 4) = 1 - P_{H_0}(T \leq 3). $$

Aus der Tabelle lesen wir $P_{H_0}(T \leq 3) = 0.930$ ab. Einsetzen ergibt:

$$ \text{P-Wert} = 1 - 0.930 = 0.070. $$

Das kleinste Niveau, bei welchem die Nullhypothese verworfen wird, beträgt also **0.07** (oder 7 %).