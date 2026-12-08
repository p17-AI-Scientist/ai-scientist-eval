

Wir zeigen die Äquivalenz in beiden Richtungen. Sei $S(t) := P(Y > t)$ die Überlebensfunktion von $Y$.

### $\implies$ Richtigkeit:
Sei $Y \sim Exp(p)$ mit $p > 0$. Die Dichte von $Y$ ist $f_Y(y) = p e^{-py}$ für $y \ge 0$. Die Überlebensfunktion berechnet sich durch Integration:
$$P(Y > t) = \int_t^\infty p e^{-py} \, dy = e^{-pt}, \quad t \ge 0.$$
Für beliebige $s, t \ge 0$ gilt mit der Definition der bedingten Wahrscheinlichkeit $P(A \mid B) = \frac{P(A \cap B)}{P(B)}$:
$$P(Y > s + t \mid Y > t) = \frac{P(\{Y > s + t\} \cap \{Y > t\})}{P(Y > t)}.$$
Da $\{Y > s + t\} \subseteq \{Y > t\}$ für $s \ge 0$, ist der Durchschnitt einfach $\{Y > s + t\}$. Einsetzen der Exponentialverteilung liefert:
$$\frac{P(Y > s + t)}{P(Y > t)} = \frac{e^{-p(s+t)}}{e^{-pt}} = e^{-ps - pt + pt} = e^{-ps} = P(Y > s).$$
Die bedingte Gedenklosigkeits-Eigenschaft ist also für die Exponentialverteilung erfüllt.

### $\Longleftarrow$ Umkehrung:
Es gelte $P(Y > s) = P(Y > s + t \mid Y > t)$ für alle $s, t \in \mathbb{R}_+$.
Unter der Annahme $P(Y > t) > 0$ folgt aus der Definition der bedingten Wahrscheinlichkeit:
$$P(Y > s + t \mid Y > t) = \frac{P(Y > s + t)}{P(Y > t)}.$$
Die gegebene Gleichung impliziert somit:
$$\frac{P(Y > s + t)}{P(Y > t)} = P(Y > s) \iff P(Y > s + t) = P(Y > s) P(Y > t).$$
Definiert man $S(t) := P(Y > t)$, so erfüllt $S$ die Funktionalgleichung
$$S(s + t) = S(s) S(t), \quad \forall s, t \ge 0.$$
Da $Y$ eine stetige Wahrscheinlichkeitsdichte besitzt, ist die Verteilungsfunktion von $Y$ und damit auch $S(t)$ stetig. Zudem gilt $S(0) = P(Y > 0) = 1$.
Die einzigen stetigen Lösungen der Cauchy-Funktionalgleichung $f(s+t) = f(s)f(t)$ mit $f(0)=1$ sind Exponentialfunktionen der Form $f(t) = e^{ct}$ für eine Konstante $c \in \mathbb{R}$.
Da $S(t)$ als Wahrscheinlichkeit im Intervall $[0,1]$ liegt und monoton fallend ist, muss $c < 0$ gelten. Setzen wir $c = -p$ mit $p > 0$, so erhalten wir:
$$S(t) = e^{-pt}, \quad t \ge 0.$$
Dies ist exakt die Überlebensfunktion der Exponentialverteilung mit Rate-Parameter $p$. Folglich gilt $Y \sim Exp(p)$.

### Fazit
Beide Implikationen sind durch严谨e Rechnung belegt. Damit ist die Äquivalenz gezeigt:
$$Y \sim Exp(p) \iff P[Y > s] = P[Y > s + t \mid Y > t], \quad s, t \in \mathbb{R}_+.$$
$\square$