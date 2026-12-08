

Wir betrachten das Anfangswertproblem
$$ y' + y = x^3, \quad y(1) = 1. $$
Dies ist eine lineare Differentialgleichung erster Ordnung. Wir lösen sie mit der Methode des Integrationsfaktors. Der Integrationsfaktor ist
$$ \mu(x) = \exp\left( \int 1 \, dx \right) = e^x. $$
Multiplikation der DGL mit $\mu(x) = e^x$ ergibt
$$ e^x y' + e^x y = x^3 e^x \iff (e^x y)' = x^3 e^x. $$
Integration nach $x$ liefert
$$ e^x y(x) = \int x^3 e^x \, dx + C. $$
Das Integral berechnen wir durch partielle Integration:
\begin{align*}
\int x^3 e^x \, dx &= x^3 e^x - 3 \int x^2 e^x \, dx \\
&= x^3 e^x - 3 \left( x^2 e^x - 2 \int x e^x \, dx \right) \\
&= x^3 e^x - 3x^2 e^x + 6 \left( x e^x - e^x \right) \\
&= e^x (x^3 - 3x^2 + 6x - 6).
\end{align*}
Damit erhalten wir die allgemeine Lösung
$$ y(x) = x^3 - 3x^2 + 6x - 6 + C e^{-x}. $$
Mit der Anfangsbedingung $y(1) = 1$ folgt
$$ y(1) = 1 - 3 + 6 - 6 + C e^{-1} = -2 + C e^{-1} = 1 \implies C e^{-1} = 3 \implies C = 3e. $$
Die Lösung des Anfangswertproblems ist somit
$$ y(x) = x^3 - 3x^2 + 6x - 6 + 3e^{1-x}. $$