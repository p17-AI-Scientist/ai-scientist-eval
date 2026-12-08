

# Answer to A4

Nach der Kettenregel für differenzierbare Funktionen ist das Produkt der Jacobimatrizen $J_f(g(t)) \cdot J_g(t)$ gleich der Jacobimatrix der zusammengesetzten Funktion $h = f \circ g$ an der Stelle $t$. Da $f: \mathbb{R}^2 \to \mathbb{R}$ und $g: \mathbb{R} \to \mathbb{R}^2$ gilt, ist $h: \mathbb{R} \to \mathbb{R}$. Die Jacobimatrix einer skalaren Funktion einer Variable ist die $1 \times 1$-Matrix, die von ihrer Ableitung gebildet wird. Wir berechnen also $h'(t)$.

Setzen wir $g(t) = \left(-t, \sqrt{\ln(t^2 + 4) + \sin(t)}\right)^\top$ in $f(x, y) = e^{\sin(x) + y^2}$ ein, so erhalten wir:
$$ h(t) = f(g(t)) = e^{\sin(-t) + \left(\sqrt{\ln(t^2 + 4) + \sin(t)}\right)^2}. $$

Wir vereinfachen den Exponenten. Zunächst gilt $\sin(-t) = -\sin(t)$. Zudem ist $t^2 + 4 \ge 4$ für alle $t \in \mathbb{R}$, also $\ln(t^2 + 4) \ge \ln 4 > 1$. Da $\sin(t) \ge -1$, ist der Ausdruck unter der Wurzel stets positiv, und es gilt $(\sqrt{A})^2 = A$. Damit ergibt sich:
$$ \sin(-t) + \left(\sqrt{\ln(t^2 + 4) + \sin(t)}\right)^2 = -\sin(t) + \ln(t^2 + 4) + \sin(t) = \ln(t^2 + 4). $$

Einsetzen in die Exponentialfunktion liefert die stark vereinfachte Form von $h$:
$$ h(t) = e^{\ln(t^2 + 4)} = t^2 + 4. $$

Die Ableitung von $h(t)$ ist:
$$ h'(t) = 2t. $$

Gemäß der Kettenregel ist das Produkt der Jacobimatrizen genau diese Ableitung. Als $1 \times 1$-Matrix geschrieben lautet das Ergebnis:
$$ J_f(g(t)) \cdot J_g(t) = \begin{pmatrix} 2t \end{pmatrix}. $$
\hfill $\square$