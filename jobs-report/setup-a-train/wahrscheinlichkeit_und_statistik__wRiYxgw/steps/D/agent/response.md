

Da $Y$ und $Z$ unabhängig sind, besitzt das Zufallspaar $(Y, Z)$ die gemeinsame Wahrscheinlichkeitsdichte
$$
f_{Y,Z}(y,z) = f_Y(y) f_Z(z) = \lambda e^{-\lambda y} \cdot \mu e^{-\mu z} \quad \text{für } y, z \geq 0.
$$

Gesucht ist die Wahrscheinlichkeit $P(Z > Y)$. Diese berechnet sich durch Integration der gemeinsamen Dichte über den Bereich $\{(y,z) \in \mathbb{R}_+^2 \mid z > y\}$:
$$
P(Z > Y) = \int_0^\infty \int_y^\infty \lambda e^{-\lambda y} \mu e^{-\mu z} \, \mathrm{d}z \, \mathrm{d}y.
$$

Wir lösen zuerst das innere Integral nach $z$:
$$
\int_y^\infty \mu e^{-\mu z} \, \mathrm{d}z = \left[ -e^{-\mu z} \right]_{z=y}^\infty = 0 - \left(-e^{-\mu y}\right) = e^{-\mu y}.
$$

Einsetzen dieses Resultats in das äußere Integral liefert:
$$
P(Z > Y) = \int_0^\infty \lambda e^{-\lambda y} e^{-\mu y} \, \mathrm{d}y = \lambda \int_0^\infty e^{-(\lambda + \mu)y} \, \mathrm{d}y.
$$

Da $\lambda, \mu > 0$ gilt, ist $\lambda + \mu > 0$ und das uneigentliche Integral konvergiert:
$$
\lambda \left[ -\frac{1}{\lambda + \mu} e^{-(\lambda + \mu)y} \right]_0^\infty = \lambda \left( 0 - \left( -\frac{1}{\lambda + \mu} \right) \right) = \frac{\lambda}{\lambda + \mu}.
$$

*Alternativer, äquivalenter Weg:* Über das Gesetz der totalen Wahrscheinlichkeit (oder bedingte Erwartung) folgt direkt:
$$
P(Z > Y) = \int_0^\infty P(Z > y \mid Y = y) f_Y(y) \, \mathrm{d}y = \int_0^\infty e^{-\mu y} \lambda e^{-\lambda y} \, \mathrm{d}y = \frac{\lambda}{\lambda + \mu}.
$$

\textbf{Antwort:} Die Wahrscheinlichkeit, dass die zweite Sonde eine längere Lebensdauer als die erste hat, beträgt
$$
P(Z > Y) = \frac{\lambda}{\lambda + \mu}.
$$
(Dabei ist $\lambda = -\ln(0{,}95)$ aus der Aufgabenstellung.)