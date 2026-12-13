

### Kritische Punkte von $f$

Ein Punkt $(x, y)$ im Definitionsbereich $D = (-3, 3) \times (-3, 3)$ ist genau dann ein kritischer Punkt von $f$, wenn der Gradient $\nabla f(x, y)$ verschwindet, d.h.
$$ \nabla f(x, y) = \begin{pmatrix} 0 \\ 0 \end{pmatrix} $$
Aus Aufgabe A2 kennen wir den Gradienten:
$$ \nabla f(x, y) = \begin{pmatrix} \cos(x) \cos(y) \\ -\sin(x) \sin(y) \end{pmatrix} $$
Wir müssen also das folgende Gleichungssystem lösen:
1) $\cos(x) \cos(y) = 0$
2) $\sin(x) \sin(y) = 0$

Aus der ersten Gleichung folgt zwingend, dass entweder $\cos(x) = 0$ oder $\cos(y) = 0$ gelten muss. Wir untersuchen diese beiden Fälle separat:

**Fall 1:** $\cos(x) = 0$
Dann ist $\sin(x) \neq 0$ (da $\sin^2(x) + \cos^2(x) = 1$). Setzt man $\sin(x) \neq 0$ in Gleichung (2) ein, ergibt sich zwingend $\sin(y) = 0$.
*   Die Lösungen für $\sin(y) = 0$ haben die Form $y = k\pi$ mit $k \in \mathbb{Z}$. Da der Definitionsbereich für $y$ das offene Intervall $(-3, 3)$ ist und $-3 < -\pi < 0 < \pi < 3$ gilt, ist die **einzige** mögliche Lösung im Definitionsbereich $y = 0$.
*   Die Lösungen für $\cos(x) = 0$ haben die Form $x = \frac{\pi}{2} + k\pi$ mit $k \in \mathbb{Z}$. Im Intervall $(-3, 3)$ kommen hier nur $k=0$ und $k=-1$ in Frage (da $\frac{3\pi}{2} \approx 4.71 > 3$). Also $x = \frac{\pi}{2}$ und $x = -\frac{\pi}{2}$.
Dies liefert die kritischen Punkte: $\left(\frac{\pi}{2}, 0\right)$ und $\left(-\frac{\pi}{2}, 0\right)$.

**Fall 2:** $\cos(y) = 0$
Analog zu Fall 1 ist dann $\sin(y) \neq 0$. Gleichung (2) erzwingt somit $\sin(x) = 0$.
*   Im Definitionsbereich $x \in (-3, 3)$ folgt hieraus die **einzige** Lösung $x = 0$.
*   Für $\cos(y) = 0$ im Intervall $(-3, 3)$ ergeben sich analog zu oben $y = \frac{\pi}{2}$ und $y = -\frac{\pi}{2}$.
Dies liefert die kritischen Punkte: $\left(0, \frac{\pi}{2}\right)$ und $\left(0, -\frac{\pi}{2}\right)$.

**Abschlussbegründung:**
Die beiden Fälle sind disjunkt, da in Fall 1 $\sin(x) \neq 0$ und in Fall 2 $\sin(y) \neq 0$ gilt. Ein Punkt, der beide Bedingungen gleichzeitig erfüllt, würde $\sin(x)\sin(y) \neq 0$ implyieren und könnte Gleichung (2) nicht erfüllen. Somit sind alle gefundenen Punkte eindeutig und vollständig.

Die kritischen Punkte von $f$ auf $(-3, 3) \times (-3, 3)$ sind:
$$ \left(\frac{\pi}{2}, 0\right), \quad \left(-\frac{\pi}{2}, 0\right), \quad \left(0, \frac{\pi}{2}\right), \quad \left(0, -\frac{\pi}{2}\right) $$