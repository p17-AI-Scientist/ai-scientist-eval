

Das Anfangswertproblem ist gegeben durch
$$y'(x) + y(x) = x^3, \quad y(1) = 1.$$

Dies ist eine lineare gewöhnliche Differentialgleichung erster Ordnung der Form $y' + p(x)y = q(x)$ mit $p(x) = 1$ und $q(x) = x^3$.

**1. Bestimmung der allgemeinen Lösung**

Wir verwenden die Methode des integrierenden Faktors. Der integrierende Faktor $\mu(x)$ ist gegeben durch
$$\mu(x) = \exp\left( \int p(x) \, dx \right) = \exp\left( \int 1 \, dx \right) = e^x.$$

Multiplikation der Differentialgleichung mit $\mu(x) = e^x$ ergibt
$$e^x y'(x) + e^x y(x) = x^3 e^x.$$

Die linke Seite lässt sich als Ableitung eines Produkts schreiben:
$$\frac{d}{dx} \left( e^x y(x) \right) = x^3 e^x.$$

Integration nach $x$ liefert
$$e^x y(x) = \int x^3 e^x \, dx + C,$$
wobei $C \in \mathbb{R}$ eine Integrationskonstante ist.

Das Integral $\int x^3 e^x \, dx$ berechnen wir mittels partieller Integration. Wir wenden dies sukzessive an:
1. $u = x^3, dv = e^x dx \implies du = 3x^2 dx, v = e^x$.
   $$\int x^3 e^x \, dx = x^3 e^x - 3 \int x^2 e^x \, dx$$
2. Für das verbleibende Integral: $u = x^2, dv = e^x dx \implies du = 2x dx, v = e^x$.
   $$\int x^2 e^x \, dx = x^2 e^x - 2 \int x e^x \, dx$$
3. Für das nächste Integral: $u = x, dv = e^x dx \implies du = dx, v = e^x$.
   $$\int x e^x \, dx = x e^x - \int e^x \, dx = x e^x - e^x$$

Einsetzen dieser Ergebnisse zurückliefert:
$$\begin{aligned}
\int x^2 e^x \, dx &= x^2 e^x - 2(x e^x - e^x) = e^x(x^2 - 2x + 2) \\
\int x^3 e^x \, dx &= x^3 e^x - 3e^x(x^2 - 2x + 2) = e^x(x^3 - 3x^2 + 6x - 6)
\end{aligned}$$

Somit ist
$$e^x y(x) = e^x(x^3 - 3x^2 + 6x - 6) + C.$$

Division durch $e^x$ ergibt die allgemeine Lösung:
$$y(x) = x^3 - 3x^2 + 6x - 6 + C e^{-x}.$$

**2. Bestimmung der speziellen Lösung**

Wir nutzen die Anfangsbedingung $y(1) = 1$, um die Konstante $C$ zu bestimmen:
$$1 = 1^3 - 3(1)^2 + 6(1) - 6 + C e^{-1}$$
$$1 = 1 - 3 + 6 - 6 + C e^{-1}$$
$$1 = -2 + C e^{-1}$$
$$3 = C e^{-1} \implies C = 3e.$$

**3. Endergebnis**

Einsetzen von $C = 3e$ in die allgemeine Lösung liefert die eindeutige Lösung des Anfangswertproblems:
$$y(x) = x^3 - 3x^2 + 6x - 6 + 3e \cdot e^{-x} = x^3 - 3x^2 + 6x - 6 + 3e^{1-x}.$$