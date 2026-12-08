

Die kritischen Punkte von $f$ sind die Punkte $(x, y)$ im Definitionsbereich $(-3, 3) \times (-3, 3)$, an denen der Gradient $\nabla f(x, y)$ der Nullvektor ist. Aus der Aufgabe A2 wissen wir, dass der Gradient durch
$$ \nabla f(x, y) = \begin{pmatrix} \cos(x) \cos(y) \\ -\sin(x) \sin(y) \end{pmatrix} $$
gegeben ist. Wir müssen also das folgende Gleichungssystem lösen:

1. $\cos(x) \cos(y) = 0$
2. $-\sin(x) \sin(y) = 0 \iff \sin(x) \sin(y) = 0$

Aus der ersten Gleichung folgt, dass entweder $\cos(x) = 0$ oder $\cos(y) = 0$ gelten muss. Wir unterscheiden zwei Fälle:

**Fall 1:** $\cos(x) = 0$
Wenn $\cos(x) = 0$, dann gilt $\sin(x)^2 = 1$, also ist $\sin(x) \neq 0$. Damit die zweite Gleichung $\sin(x) \sin(y) = 0$ erfüllt ist, muss zwingend gelten:
$$ \sin(y) = 0 $$

Wir suchen nun die Lösungen für $x, y \in (-3, 3)$:
- $\cos(x) = 0 \implies x = \frac{\pi}{2} + k\pi$ für $k \in \mathbb{Z}$. Im Intervall $(-3, 3)$ sind die Lösungen $x \in \{ -\frac{\pi}{2}, \frac{\pi}{2} \}$ (da $\frac{\pi}{2} \approx 1,57$).
- $\sin(y) = 0 \implies y = m\pi$ für $m \in \mathbb{Z}$. Da $\pi > 3$, ist die einzige Lösung im Intervall $(-3, 3)$: $y = 0$.

Dies liefert die kritischen Punkte $P_1(\frac{\pi}{2}, 0)$ und $P_2(-\frac{\pi}{2}, 0)$.

**Fall 2:** $\cos(y) = 0$
Analog folgt daraus $\sin(y)^2 = 1$, also $\sin(y) \neq 0$. Damit die zweite Gleichung $\sin(x) \sin(y) = 0$ erfüllt ist, muss gelten:
$$ \sin(x) = 0 $$

Wir suchen die Lösungen für $x, y \in (-3, 3)$:
- $\sin(x) = 0 \implies x = n\pi$ für $n \in \mathbb{Z}$. Im Intervall $(-3, 3)$ ist $x = 0$ die einzige Lösung.
- $\cos(y) = 0 \implies y = \frac{\pi}{2} + l\pi$ für $l \in \mathbb{Z}$. Wie oben ergibt sich $y \in \{ -\frac{\pi}{2}, \frac{\pi}{2} \}$.

Dies liefert die kritischen Punkte $P_3(0, \frac{\pi}{2})$ und $P_4(0, -\frac{\pi}{2})$.

Da die Fälle disjunkt sind (in Fall 1 ist $\sin(x) \neq 0$, in Fall 2 ist $\sin(x) = 0$), sind dies alle kritischen Punkte im Definitionsbereich.

**Zusammenfassung der kritischen Punkte:**
$$ \left( \frac{\pi}{2}, 0 \right), \quad \left( -\frac{\pi}{2}, 0 \right), \quad \left( 0, \frac{\pi}{2} \right), \quad \left( 0, -\frac{\pi}{2} \right) $$