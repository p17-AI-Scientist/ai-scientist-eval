

Die Funktionen $\sin: \mathbb{R} \to \mathbb{R}$ und $\cos: \mathbb{R} \to \mathbb{R}$ sind auf ganz $\mathbb{R}$ unendlich oft differenzierbar ($C^\infty$). Dies ist ein Standardresultat der Analysis, da ihre Ableitungen (z.B. $(\sin x)' = \cos x$ und $(\cos x)' = -\sin x$) stetig sind und dieser Differenzierungsprozess beliebig oft wiederholt werden kann.

Die Funktion $f$ kann als Produkt dieser beiden Funktionen geschrieben werden, betrachtet als Funktionen auf dem Produktbereich. Spezifisch gilt:
$$ f(x, y) = (\sin \circ \pi_1)(x, y) \cdot (\cos \circ \pi_2)(x, y) $$
wobei $\pi_1(x, y) = x$ und $\pi_2(x, y) = y$ die kanonischen Projektionsabbildungen auf die Koordinaten sind.

Da die Projektionen $\pi_1$ und $\pi_2$ linear und damit $C^\infty$ sind, und die Mengen der $C^\infty$-Funktionen unter Verknüpfung (Komposition) und Multiplikation abgeschlossen sind, folgt, dass $f$ eine $C^\infty$-Funktion auf dem Definitionsbereich $(-3, 3) \times (-3, 3)$ ist.