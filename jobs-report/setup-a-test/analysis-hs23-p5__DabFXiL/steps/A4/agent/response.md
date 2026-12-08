

Die gegebene Differentialgleichung lautet
$$
y'(x) + y(x) = x^3, \quad x \in (0, \infty),
$$
mit der Anfangsbedingung $y(1) = 1$. Da die Koeffizientenfunktion $p(x) = 1$ und die Inhomogenität $q(x) = x^3$ auf ganz $\mathbb{R}$ (und somit insbesondere auf $(0, \infty)$) stetig sind, garantiert der Existenz- und Eindeutigkeitssatz für lineare DGLn erster Ordnung die Existenz einer eindeutig bestimmten globalen Lösung auf $(0, \infty)$.

Um diese Lösung explizit zu bestimmen, verwenden wir die Methode des Integrationsfaktors. Die Gleichung ist vom Typ $y' + p(x)y = q(x)$ mit $p(x) = 1$. Der Integrationsfaktor $\mu(x)$ berechnet sich zu
$$
\mu(x) = \exp\left( \int p(x) \, dx \right) = e^x.
$$
Multiplikation der gesamten Differentialgleichung mit $\mu(x) = e^x$ ergibt
$$
e^x y'(x) + e^x y(x) = x^3 e^x,
$$
wobei die linke Seite genau die Ableitung des Produkts $e^x y(x)$ ist:
$$
(e^x y(x))' = x^3 e^x.
$$
Integration nach $x$ liefert
$$
e^x y(x) = \int x^3 e^x \, dx + C, \quad C \in \mathbb{R}.
$$
Das Integral auf der rechten Seite lösen wir durch dreimalige partielle Integration:
$$
\begin{aligned}
\int x^3 e^x \, dx &= x^3 e^x - 3 \int x^2 e^x \, dx \\
&= x^3 e^x - 3 \left( x^2 e^x - 2 \int x e^x \, dx \right) \\
&= x^3 e^x - 3x^2 e^x + 6 \left( x e^x - \int e^x \, dx \right) \\
&= e^x (x^3 - 3x^2 + 6x - 6).
\end{aligned}
$$
Daraus folgt allgemein
$$
e^x y(x) = e^x (x^3 - 3x^2 + 6x - 6) + C.
$$
Division durch $e^x$ (bzw. Multiplikation mit $e^{-x}$) ergibt die allgemeine Lösung
$$
y(x) = x^3 - 3x^2 + 6x - 6 + C e^{-x}.
$$
Nun bestimmen wir die Integrationskonstante $C$ mithilfe der Anfangsbedingung $y(1) = 1$:
$$
y(1) = 1^3 - 3(1)^2 + 6(1) - 6 + C e^{-1} = 1 - 3 + 6 - 6 + C e^{-1} = -2 + C e^{-1}.
$$
Gleichsetzen mit der Vorgabe $y(1) = 1$ liefert
$$
-2 + C e^{-1} = 1 \implies C e^{-1} = 3 \implies C = 3e.
$$
Einsetzen von $C = 3e$ in die allgemeine Lösung ergibt die eindeutige Lösung des Anfangswertproblems:
$$
y(x) = x^3 - 3x^2 + 6x - 6 + 3e \cdot e^{-x} = x^3 - 3x^2 + 6x - 6 + 3e^{1-x}.
$$

**Ergebnis:**
Die Lösung des Anfangswertproblems ist
$$
y(x) = x^3 - 3x^2 + 6x - 6 + 3e^{1-x}.
$$