

Wir definieren die Überlebensfunktion (Survival Function) $S(y) := P(Y > y)$ für $y \ge 0$. Da $Y$ eine stetige Dichte auf $\mathbb{R}_+$ besitzt, ist $S: [0, \infty) \to [0,1]$ stetig, nicht steigend, erfüllt $S(0)=1$ und $\lim_{y\to\infty} S(y) = 0$.

**Richtung $\Rightarrow$ (Notwendigkeit):**
Angenommen $Y \sim \text{Exp}(p)$ mit $p > 0$. Dann gilt für die Überlebensfunktion $S(y) = e^{-py}$ für alle $y \ge 0$. 
Die linke Seite der behaupteten Gleichung ist $P(Y > s) = e^{-ps}$.
Für die rechte Seite nutzen wir die Definition der bedingten Wahrscheinlichkeit. Da $s, t \ge 0$, gilt $\{Y > s+t\} \subseteq \{Y > t\}$, also ist der Schnitt einfach $\{Y > s+t\}$. Es folgt:
$$
P(Y > s+t \mid Y > t) = \frac{P(Y > s+t \cap Y > t)}{P(Y > t)} = \frac{P(Y > s+t)}{P(Y > t)} = \frac{e^{-p(s+t)}}{e^{-pt}} = e^{-ps}.
$$
Damit ist $P(Y > s) = P(Y > s+t \mid Y > t)$ für alle $s, t \ge 0$ gezeigt.

**Richtung $\Leftarrow$ (Hinreichend):**
Angenommen es gilt $P(Y > s) = P(Y > s+t \mid Y > t)$ für alle $s, t \ge 0$. Nach Definition der bedingten Wahrscheinlichkeit (und unter der Voraussetzung, dass $P(Y > t) > 0$, was durch die Existenz einer stetigen Dichte auf $\mathbb{R}_+$ und die Eigenschaft für alle $t$ gesichert ist) gilt:
$$
P(Y > s) = \frac{P(Y > s+t)}{P(Y > t)} \implies S(s+t) = S(s)S(t) \quad \forall s, t \ge 0.
$$
Dies ist eine kontinuierliche Form der Cauchy-Funktionalgleichung $S(s+t) = S(s)S(t)$. Da $S$ stetig ist, $S(0)=1$ und $S(y) \in [0,1]$ gilt, ist die einzige Lösung diese Exponentialform:
$$
S(y) = e^{-py} \quad \text{für ein } p \in \mathbb{R}.
$$
Da $S$ eine Überlebensfunktion einer Zufallsvariable auf $\mathbb{R}_+$ ist, muss $S$ monoton fallend sein und $\lim_{y\to\infty} S(y) = 0$ gelten. Dies erzwingt $p > 0$. 
Die Überlebensfunktion $S(y) = e^{-py}$ für $p>0$ charakterisiert eindeutig die Exponentialverteilung mit Parameter $p$. Differentiation liefert die Wahrscheinlichkeitsdichte $f(y) = -S'(y) = p e^{-py}$ für $y \ge 0$, also $Y \sim \text{Exp}(p)$.

Damit ist die Äquivalenz $Y \sim \text{Exp}(p) \iff P[Y > s] = P[Y > s + t \mid Y > t]$ für alle $s, t \in \mathbb{R}_+$ nachgewiesen.