

# Lösung zu Frage C

Um die bedingte Wahrscheinlichkeitsdichte von $L$ gegeben $M=m$ zu berechnen, verwenden wir die Definition der bedingten Dichte:

$$
f_{L|M}(l|m) = \frac{f_{L,M}(l,m)}{f_M(m)}.
$$

Hierbei setzen wir die Ergebnisse aus den vorangegangenen Aufgaben ein.

Aus **Aufgabe A** kennen wir die Wahrscheinlichkeitsdichte von $M$:
$$
f_M(m) = 3m^2 \quad \text{für } m \in (0, 1).
$$

Aus **Aufgabe B** kennen wir die gemeinsame Wahrscheinlichkeitsdichte von $L$ und $M$:
$$
f_{L,M}(l,m) = 6(m - l) \quad \text{für } 0 \le l < m \le 1.
$$

Einsetzen dieser Ausdrücke in die Formel für die bedingte Dichte liefert für den Bereich $0 \le l < m$:

$$
f_{L|M}(l|m) = \frac{6(m - l)}{3m^2} = \frac{2(m - l)}{m^2}.
$$

Für $l \ge m$ oder außerhalb des Support-Bereichs von $M$ ist die Dichte $0$.

Zusammengefasst lautet die bedingte Wahrscheinlichkeitsdichte:

$$
f_{L|M}(l|m) = 
\begin{cases} 
\frac{2(m - l)}{m^2} & 0 \le l < m, \\
0 & \text{sonst}.
\end{cases}
$$

**Verifikation:**
Um sicherzustellen, dass es sich um eine gültige Dichte handelt, integrieren wir über den Definitionsbereich von $l$:

$$
\int_{0}^{m} \frac{2(m - l)}{m^2} \, dl = \frac{2}{m^2} \left[ ml - \frac{l^2}{2} \right]_{0}^{m} = \frac{2}{m^2} \left( m^2 - \frac{m^2}{2} \right) = \frac{2}{m^2} \cdot \frac{m^2}{2} = 1.
$$

Die Integraleigenschaft ist erfüllt.