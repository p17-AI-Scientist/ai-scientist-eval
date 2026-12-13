

Hier ist die Lösung des Anfangswertproblems:
$$y' + y = x^3, \quad y(1) = 1.$$

Dies ist eine lineare Differentialgleichung erster Ordnung der Form $y' + p(x)y = q(x)$ mit $p(x) = 1$ und $q(x) = x^3$.

**1. Bestimmung der allgemeinen Lösung**

Wir verwenden die Methode des integrierenden Faktors. Der integrierende Faktor $\mu(x)$ ist gegeben durch
$$\mu(x) = \exp\left( \int p(x) \, dx \right) = \exp\left( \int 1 \, dx \right) = e^x.$$

Multiplikation der Differentialgleichung mit $e^x$ ergibt:
$$e^x y' + e^x y = x^3 e^x.$$
Die linke Seite entspricht der Ableitung des Produkts $e^x y$:
$$(e^x y)' = x^3 e^x.$$

Integration nach $x$ liefert:
$$e^x y(x) = \int x^3 e^x \, dx.$$

Das Integral auf der rechten Seite berechnen wir durch mehrfache partielle Integration:
\begin{align*}
\int x^3 e^x \, dx &= x^3 e^x - \int 3x^2 e^x \, dx \\
&= x^3 e^x - \left( 3x^2 e^x - \int 6x e^x \, dx \right) \\
&= x^3 e^x - 3x^2 e^x + \left( 6x e^x - \int 6 e^x \, dx \right) \\
&= x^3 e^x - 3x^2 e^x + 6x e^x - 6 e^x + C \\
&= e^x (x^3 - 3x^2 + 6x - 6) + C,
\end{align*}
wobei $C \in \mathbb{R}$ eine Integrationskonstante ist.

Daraus folgt für die allgemeine Lösung $y(x)$ durch Division durch $e^x$:
$$y(x) = x^3 - 3x^2 + 6x - 6 + C e^{-x}.$$

**2. Bestimmung der speziellen Lösung**

Wir setzen die Anfangsbedingung $y(1) = 1$ in die allgemeine Lösung ein:
$$1 = 1^3 - 3(1)^2 + 6(1) - 6 + C e^{-1}.$$
Dies vereinfacht sich zu:
$$1 = 1 - 3 + 6 - 6 + C e^{-1} \implies 1 = -2 + C e^{-1}.$$
Auflösen nach $C$:
$$C e^{-1} = 3 \implies C = 3e.$$

**Ergebnis**

Die eindeutige Lösung des Anfangswertproblems lautet:
$$y(x) = x^3 - 3x^2 + 6x - 6 + 3e^{1-x}.$$