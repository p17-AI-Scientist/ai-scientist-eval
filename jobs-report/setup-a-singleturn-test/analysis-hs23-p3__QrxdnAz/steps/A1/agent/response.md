

Die Funktion $f(x, y) = \sin(x) \cos(y)$ ist eine $C^\infty$-Funktion, da:

1. Die einvariablen Funktionen $g(x) = \sin(x)$ und $h(y) = \cos(y)$ auf ganz $\mathbb{R}$ bekanntermaßen unendlich oft stetig differenzierbar sind. Für jede Ordnung $k \in \mathbb{N}_0$ sind die Ableitungen von der Form $\pm \sin(\cdot)$ oder $\pm \cos(\cdot)$ und somit auf ganz $\mathbb{R}$ stetig.
2. Das Produkt zweier $C^\infty$-Funktionen ist wieder eine $C^\infty$-Funktion. Da $f(x, y) = g(x) h(y)$ das Produkt einer Funktion in $x$ und einer Funktion in $y$ ist, die jeweils auf ganz $\mathbb{R}$ glatt sind, ist $f$ auch auf der offenen Menge $(-3, 3) \times (-3, 3)$ eine $C^\infty$-Funktion.
3. Formal lässt sich dies durch die Existenz und Stetigkeit aller gemischten partiellen Ableitungen begründen: Für beliebige $m, n \in \mathbb{N}_0$ gilt
   $$ \frac{\partial^{m+n} f}{\partial x^m \partial y^n}(x, y) = \frac{d^m}{dx^m}(\sin x) \cdot \frac{d^n}{dy^n}(\cos y), $$
   welche aufgrund der Stetigkeit der Sinus- und Kosinusableitungen auf der gesamten Definitionsmenge stetig sind.

Somit ist $f$ auf $(-3, 3) \times (-3, 3)$ eine $C^\infty$-Funktion.