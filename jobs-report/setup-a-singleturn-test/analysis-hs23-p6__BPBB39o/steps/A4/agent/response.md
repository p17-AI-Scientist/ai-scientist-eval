

Zur Berechnung des Produkts der Jacobimatrizen $J_f(g(t)) \cdot J_g(t)$ nutzen wir die Kettenregel für multivariate Funktionen. Für die Verkettung $h = f \circ g$ gilt allgemein:
$$ J_h(t) = J_f(g(t)) \cdot J_g(t). $$
Da $f: \mathbb{R}^2 \to \mathbb{R}$ und $g: \mathbb{R} \to \mathbb{R}^2$ ist, ist die Komposition $h: \mathbb{R} \to \mathbb{R}$ eine skalare Funktion. Ihre Jacobimatrix ist die $1 \times 1$-Matrix, die den Ableitungswert $h'(t)$ enthält.

Wir berechnen zunächst die explizite Form der Verkettung $h(t) = f(g(t))$:
$$ h(t) = f\left(-t, \sqrt{\ln(t^2 + 4) + \sin(t)}\right) = e^{\sin(-t) + \left(\sqrt{\ln(t^2 + 4) + \sin(t)}\right)^2}. $$
Für alle $t \in \mathbb{R}$ gilt $t^2 + 4 \ge 4$, somit $\ln(t^2 + 4) \ge \ln(4) > 1$. Da zusätzlich $\sin(t) \ge -1$, ist das Argument unter der Wurzel stets strikt positiv. Wir können daher die Wurzel quadrieren:
$$ \left(\sqrt{\ln(t^2 + 4) + \sin(t)}\right)^2 = \ln(t^2 + 4) + \sin(t). $$
Damit vereinfacht sich der Exponent der Exponentialfunktion erheblich:
$$ \sin(-t) + \ln(t^2 + 4) + \sin(t) = -\sin(t) + \ln(t^2 + 4) + \sin(t) = \ln(t^2 + 4). $$
Die Verkettung reduziert sich somit auf:
$$ h(t) = e^{\ln(t^2 + 4)} = t^2 + 4. $$
Die Ableitung dieser Funktion nach $t$ ist:
$$ h'(t) = \frac{d}{dt}(t^2 + 4) = 2t. $$
Nach der Kettenregel entspricht dies dem gesuchten Produkt der Jacobimatrizen:
$$ J_f(g(t)) \cdot J_g(t) = \begin{pmatrix} 2t \end{pmatrix}. $$