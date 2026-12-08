

Der P-Wert ist definiert als das kleinste Signifikanzniveau $\alpha$, bei dem die Nullhypothese verworfen wird. Er entspricht der Wahrscheinlichkeit, unter der Nullhypothese einen Wert der Teststatistik zu erhalten, der mindestens so extrem ist wie der beobachtete Wert.

Da die Alternativhypothese einseitig nach oben gerichtet ist ($H_1: p > 1/6$), gilt für den P-Wert:
$$ \text{P-Wert} = P_{H_0}(T \geq t_{\text{obs}}) $$

Aus Aufgabe A ist bekannt, dass der beobachtete Wert der Teststatistik $t_{\text{obs}} = 4$ beträgt. Unter der Nullhypothese gilt für die Teststatistik $T \sim \text{Bin}\left(10, \frac{1}{6}\right)$.

Wir berechnen die Wahrscheinlichkeit unter Verwendung der kumulativen Verteilungsfunktion und Tabelle 1:
$$
\begin{aligned}
P_{H_0}(T \geq 4) &= 1 - P_{H_0}(T \leq 3)
\end{aligned}
$$

Dem Tabellenwert für $k=3$ entnehmen wir:
$$ P_{1/6}(T \leq 3) = 0.930 $$

Damit ergibt sich:
$$
\begin{aligned}
\text{P-Wert} &= 1 - 0.930 \\
&= 0.070
\end{aligned}
$$

Das kleinste Niveau, bei welchem die Nullhypothese verworfen wird, beträgt **0.070** ($7.0\%$).