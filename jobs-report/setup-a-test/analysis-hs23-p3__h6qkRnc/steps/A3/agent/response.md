

Ein Punkt $(x, y)$ ist genau dann ein kritischer Punkt von $f$, wenn der Gradient $\nabla f(x, y)$ der Nullvektor ist. Aus der Lösung zu A2 kennen wir den Gradienten:

$$
\nabla f(x, y) = \begin{pmatrix} \cos(x)\cos(y) \\ -\sin(x)\sin(y) \end{pmatrix}.
$$

Wir suchen also alle $(x, y) \in (-3, 3) \times (-3, 3)$, die das folgende Gleichungssystem erfüllen:

$$
\begin{cases}
\cos(x)\cos(y) = 0 & (1) \\
-\sin(x)\sin(y) = 0 & (2)
\end{cases}
$$

**Fallunterscheidung:**

Aus Gleichung (1) folgt, dass entweder $\cos(x) = 0$ oder $\cos(y) = 0$ gelten muss.

**Fall 1: $\cos(x) = 0$**
Im Intervall $(-3, 3)$ (wobei $\pi/2 \approx 1,57$ und $3 < 2\pi$) sind die einzigen Lösungen für $x$:
$$ x_1 = \frac{\pi}{2} \quad \text{und} \quad x_2 = -\frac{\pi}{2}. $$
In beiden Fällen ist $\sin(x) \neq 0$ (genau $\pm 1$). Setzen wir dies in Gleichung (2) ein ($-\sin(x)\sin(y) = 0$), so folgt zwingend:
$$ \sin(y) = 0. $$
Im Intervall $(-3, 3)$ ist die einzige Lösung für $y$:
$$ y_1 = 0. \quad (\text{da } \pm \pi \approx \pm 3,14 \text{ außerhalb des Intervalls liegen}). $$
Damit erhalten wir die kritischen Punkte:
$$ P_1 = \left( \frac{\pi}{2}, 0 \right) \quad \text{und} \quad P_2 = \left( -\frac{\pi}{2}, 0 \right). $$

**Fall 2: $\cos(y) = 0$**
Analog zu Fall 1 sind die einzigen Lösungen für $y$ im Intervall $(-3, 3)$:
$$ y_3 = \frac{\pi}{2} \quad \text{und} \quad y_4 = -\frac{\pi}{2}. $$
Hier ist $\sin(y) \neq 0$. Gleichung (2) ($-\sin(x)\sin(y) = 0$) erfordert daher:
$$ \sin(x) = 0. $$
Im Intervall $(-3, 3)$ ist die einzige Lösung für $x$:
$$ x_3 = 0. $$
Damit erhalten wir die weiteren kritischen Punkte:
$$ P_3 = \left( 0, \frac{\pi}{2} \right) \quad \text{und} \quad P_4 = \left( 0, -\frac{\pi}{2} \right). $$

**Ergebnis:**

Die Menge der kritischen Punkte von $f$ ist:
$$
\left\{ \left( \frac{\pi}{2}, 0 \right), \left( -\frac{\pi}{2}, 0 \right), \left( 0, \frac{\pi}{2} \right), \left( 0, -\frac{\pi}{2} \right) \right\}.
$$