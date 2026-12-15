

**Antwort zu Frage A3**

Die kritischen Punkte einer differenzierbaren Funktion auf einer offenen Menge sind genau die Stellen, an denen der Gradient verschwindet. Da $f$ nach A1 eine $C^\infty$-Funktion ist, genügt es, $\nabla f(x, y) = \mathbf{0}$ zu lösen.

Aus Aufgabe A2 kennen wir den Gradienten:
$$
\nabla f(x, y) = \begin{pmatrix} \cos(x) \cos(y) \\ -\sin(x) \sin(y) \end{pmatrix}.
$$

Wir setzen $\nabla f(x, y) = \begin{pmatrix} 0 \\ 0 \end{pmatrix}$ und erhalten das folgende Gleichungssystem:
\begin{align}
1. \quad & \cos(x) \cos(y) = 0 \\
2. \quad & -\sin(x) \sin(y) = 0
\end{align}

Aus Gleichung (1) folgt, dass entweder $\cos(x) = 0$ oder $\cos(y) = 0$ gelten muss. Wir untersuchen diese beiden Fälle separat im Definitionsbereich $(-3, 3) \times (-3, 3)$.

\textbf{Fall 1: $\cos(x) = 0$}
Die allgemeine Lösung lautet $x = \frac{\pi}{2} + k\pi$ für $k \in \mathbb{Z}$. 
Da $-3 < x < 3$ und $\frac{\pi}{2} \approx 1{,}57 < 3$, sind die einzigen zulässigen Werte im Definitionsbereich $x = \frac{\pi}{2}$ und $x = -\frac{\pi}{2}$.
Für diese $x$-Koordinaten gilt stets $\sin(x) \neq 0$ (es ist $\sin(\pm \frac{\pi}{2}) = \pm 1$).
Damit Gleichung (2) erfüllt ist, muss daher zwingend $\sin(y) = 0$ sein.
Die Lösungen von $\sin(y) = 0$ sind $y = m\pi$ für $m \in \mathbb{Z}$. 
Im Intervall $(-3, 3)$ gibt es nur die Lösung $y = 0$ (da $\pi \approx 3{,}14 > 3$).
Dies liefert die kritischen Punkte:
$$ P_1 = \left(\frac{\pi}{2}, 0\right), \quad P_2 = \left(-\frac{\pi}{2}, 0\right). $$

\textbf{Fall 2: $\cos(y) = 0$}
Analog folgt hier $y = \frac{\pi}{2} + m\pi$ für $m \in \mathbb{Z}$, also innerhalb des Definitionsbereichs $y = \frac{\pi}{2}$ und $y = -\frac{\pi}{2}$.
Für diese Werte gilt $\sin(y) \neq 0$. 
Damit Gleichung (2) erfüllt ist, muss daher $\sin(x) = 0$ gelten.
Die einzige Lösung für $\sin(x) = 0$ im Intervall $(-3, 3)$ ist $x = 0$.
Dies liefert die weiteren kritischen Punkte:
$$ P_3 = \left(0, \frac{\pi}{2}\right), \quad P_4 = \left(0, -\frac{\pi}{2}\right). $$

\textbf{Zusammenfassung}
Die kritischen Punkte von $f$ auf $(-3, 3) \times (-3, 3)$ sind insgesamt vier Punkte:
$$
\left(\pm \frac{\pi}{2}, 0\right) \quad \text{und} \quad \left(0, \pm \frac{\pi}{2}\right).
$$