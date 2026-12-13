

### Lösung für Frage A4

Nach der Kettenregel für die Ableitung von Funktionenkompositionen ist das Produkt der Jacobimatrizen
$$J_f(g(t)) \cdot J_g(t)$$
gleich der Ableitung der skalaren Funktion $h(t) = (f \circ g)(t) = f(g_1(t), g_2(t))$. Da $f: \mathbb{R}^2 \to \mathbb{R}$ und $g: \mathbb{R} \to \mathbb{R}^2$, ist $J_f(g(t))$ eine $1 \times 2$-Matrix und $J_g(t)$ eine $2 \times 1$-Matrix; ihr Produkt ist ein $1 \times 1$-Matrix (skalar), welches genau $h'(t)$ entspricht.

Wir berechnen $h(t)$ explizit durch Einsetzen von $g(t) = (x(t), y(t))$ mit
$$x(t) = -t, \quad y(t) = \sqrt{\ln(t^2 + 4) + \sin(t)}.$$

Einsetzen in $f(x, y) = e^{\sin(x) + y^2}$ liefert:
\begin{align*}
h(t) &= f(g(t)) = e^{\sin(x(t)) + y(t)^2} \\
&= e^{\sin(-t) + \left(\sqrt{\ln(t^2 + 4) + \sin(t)}\right)^2}.
\end{align*}
Da $\sin(-t) = -\sin(t)$ und das Quadrat die Wurzel aufhebt, kürzt sich der Exponent elegant zu:
$$\sin(-t) + \ln(t^2 + 4) + \sin(t) = \ln(t^2 + 4).$$
Somit gilt für alle $t \in \mathbb{R}$ (da $t^2 + 4 > 0$):
$$h(t) = e^{\ln(t^2 + 4)} = t^2 + 4.$$

Die Ableitung nach $t$ ist trivial:
$$h'(t) = \frac{d}{dt}(t^2 + 4) = 2t.$$

**Ergebnis:**
Das gesuchte Produkt der Jacobimatrizen ist das $1 \times 1$-Matrix
$$J_f(g(t)) \cdot J_g(t) = \begin{pmatrix} 2t \end{pmatrix} \quad (\text{bzw. einfach } 2t).$$