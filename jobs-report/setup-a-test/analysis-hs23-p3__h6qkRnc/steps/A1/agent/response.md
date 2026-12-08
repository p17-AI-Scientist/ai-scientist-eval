

Die Funktionen $\sin: \mathbb{R} \to \mathbb{R}$ und $\cos: \mathbb{R} \to \mathbb{R}$ sind auf ganz $\mathbb{R}$ unendlich oft stetig differenzierbar ($C^\infty$), da ihre Ableitungen zyklisch zwischen $\sin$, $\cos$, $-\sin$ und $-\cos$ wechseln und somit für jede Ordnung existieren und stetig sind.

Die Funktion $f(x, y) = \sin(x) \cos(y)$ ist das Produkt der Funktionen $g(x, y) = \sin(x)$ und $h(x, y) = \cos(y)$. Da das Produkt von zwei $C^\infty$-Funktionen selbst eine $C^\infty$-Funktion ist, folgt daraus, dass $f$ auf der offenen Menge $(-3, 3) \times (-3, 3)$ unendlich oft stetig differenzierbar ist.

Alternativ kann man dies direkt über die Existenz und Stetigkeit aller partiellen Ableitungen begründen: Für beliebige Ableitungsindizes $\alpha, \beta \in \mathbb{N}_0$ gilt
$$ \frac{\partial^{\alpha+\beta} f}{\partial x^\alpha \partial y^\beta}(x, y) = \left( \frac{d^\alpha}{dx^\alpha} \sin(x) \right) \cdot \left( \frac{d^\beta}{dy^\beta} \cos(y) \right). $$
Da die Ableitungen von Sinus und Kosinus stets stetig sind, sind auch alle gemischten partiellen Ableitungen von $f$ auf dem Definitionsbereich stetig. Damit ist $f$ per Definition eine $C^\infty$-Funktion.