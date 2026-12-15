

Zur Lösung der linearen Differentialgleichung erster Ordnung
$$y' + y = x^3$$
bestimmen wir zunächst den integrierenden Faktor. Für die Koeffizientenfunktion $p(x) = 1$ erhalten wir
$$\mu(x) = e^{\int 1 \, dx} = e^x.$$

Multiplizieren wir die Differentialgleichung mit dem integrierenden Faktor $\mu(x) = e^x$, so lässt sich die linke Seite als Ableitung eines Produkts schreiben:
$$e^x y' + e^x y = x^3 e^x \iff (e^x y)' = x^3 e^x.$$

Nun integrieren wir beide Seiten nach $x$:
$$e^x y = \int x^3 e^x \, dx.$$

Das unbestimmte Integral auf der rechten Seite berechnen wir durch wiederholte partielle Integration:
\begin{align*}
\int x^3 e^x \, dx &= x^3 e^x - 3 \int x^2 e^x \, dx \\
&= x^3 e^x - 3 \left( x^2 e^x - 2 \int x e^x \, dx \right) \\
&= x^3 e^x - 3x^2 e^x + 6 \int x e^x \, dx \\
&= x^3 e^x - 3x^2 e^x + 6 \left( x e^x - \int e^x \, dx \right) \\
&= x^3 e^x - 3x^2 e^x + 6x e^x - 6e^x + C \\
&= e^x (x^3 - 3x^2 + 6x - 6) + C,
\end{align*}
wobei $C \in \mathbb{R}$ eine Integrationskonstante ist.

Daraus folgt nach Division durch $e^x$ die allgemeine Lösung:
$$y(x) = x^3 - 3x^2 + 6x - 6 + C e^{-x}.$$

Um die Konstante $C$ mittels der Anfangsbedingung $y(1) = 1$ eindeutig zu bestimmen, setzen wir $x = 1$ in die allgemeine Lösung ein:
$$1 = 1^3 - 3(1)^2 + 6(1) - 6 + C e^{-1}$$
$$1 = 1 - 3 + 6 - 6 + C e^{-1}$$
$$1 = -2 + C e^{-1}.$$

Daraus ergibt sich:
$$C e^{-1} = 3 \iff C = 3e.$$

Einsetzen dieses Wertes für $C$ in die allgemeine Lösung liefert die eindeutige Lösung des Anfangswertproblems:
$$y(x) = x^3 - 3x^2 + 6x - 6 + 3e \cdot e^{-x} = x^3 - 3x^2 + 6x - 6 + 3e^{1-x}.$$