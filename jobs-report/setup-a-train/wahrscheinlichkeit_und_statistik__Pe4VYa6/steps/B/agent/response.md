

**Berechnung des P-Werts**

Der P-Wert $\alpha_{\min}$ ist definiert als die kleinste Irrtumswahrscheinlichkeit 1. Art, bei der die Nullhypothese zum gegebenen Signifikanzniveau verworfen werden würde. Bei dem einseitigen Test gegen $H_1: p > \frac{1}{6}$ entspricht dies der Wahrscheinlichkeit unter $H_0$, einen Teststatistikwert $T$ zu erhalten, der mindestens so groß ist wie der beobachtete Wert $t_{\text{obs}} = 4$.

Es gilt somit:
$$ \alpha_{\min} = P_{H_0}(T \geq 4) $$

Unter der Nullhypothese $H_0: p = \frac{1}{6}$ folgt $T$ der Binomialverteilung $\text{Bin}(10, \frac{1}{6})$. Mit Hilfe der Verteilungsfunktion (Tabelle 1) lässt sich diese Wahrscheinlichkeit berechnen als:
$$ P_{H_0}(T \geq 4) = 1 - P_{H_0}(T \leq 3) $$

Der Wert für $k=3$ entnommen aus der Tabelle ist $0.930$. Damit folgt:
$$ \alpha_{\min} = 1 - 0.930 = 0.070 $$

Das kleinste Niveau, bei dem die Nullhypothese verworfen wird, beträgt somit **7%** (oder $0.07$).