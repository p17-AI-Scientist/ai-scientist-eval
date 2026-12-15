

# Lösung zu A4

Die kritischen Punkte der Funktion $f(x,y) = \sin(x)\cos(y)$ (aus Aufgabe A3) sind:
$$P_1 = \left(\frac{\pi}{2}, 0\right), \quad P_2 = \left(-\frac{\pi}{2}, 0\right), \quad P_3 = \left(0, \frac{\pi}{2}\right), \quad P_4 = \left(0, -\frac{\pi}{2}\right).$$

Um die Art dieser kritischen Punkte zu bestimmen, untersuchen wir die Hesse-Matrix von $f$ an den Stellen $P_i$:
$$H_f(x,y) = \begin{pmatrix} f_{xx}(x,y) & f_{xy}(x,y) \\ f_{yx}(x,y) & f_{yy}(x,y) \end{pmatrix} = \begin{pmatrix} -\sin(x)\cos(y) & -\cos(x)\sin(y) \\ -\cos(x)\sin(y) & -\sin(x)\cos(y) \end{pmatrix}.$$

**1. Untersuchung von $P_1 = (\frac{\pi}{2}, 0)$:**
Einsetzen der Koordinaten ergibt:
$$H_f(P_1) = \begin{pmatrix} -1 & 0 \\ 0 & -1 \end{pmatrix}.$$
Die Determinante ist $\det(H_f(P_1)) = 1 > 0$ und die zweite Ableitung $f_{xx}(P_1) = -1 < 0$. Die Hesse-Matrix ist negativ definit. 
$\Rightarrow$ Es liegt in $P_1$ ein **lokales Maximum** vor.

**2. Untersuchung von $P_2 = (-\frac{\pi}{2}, 0)$:**
Einsetzen der Koordinaten ergibt:
$$H_f(P_2) = \begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix}.$$
Die Determinante ist $\det(H_f(P_2)) = 1 > 0$ und $f_{xx}(P_2) = 1 > 0$. Die Hesse-Matrix ist positiv definit.
$\Rightarrow$ Es liegt in $P_2$ ein **lokales Minimum** vor.

**3. Untersuchung von $P_3 = (0, \frac{\pi}{2})$:**
Einsetzen der Koordinaten ergibt:
$$H_f(P_3) = \begin{pmatrix} 0 & -1 \\ -1 & 0 \end{pmatrix}.$$
Die Determinante ist $\det(H_f(P_3)) = -1 < 0$. Da die Determinante negativ ist, ist die Hesse-Matrix indefinit.
$\Rightarrow$ Es liegt in $P_3$ ein **Sattelpunkt** vor.

**4. Untersuchung von $P_4 = (0, -\frac{\pi}{2})$:**
Einsetzen der Koordinaten ergibt:
$$H_f(P_4) = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}.$$
Die Determinante ist $\det(H_f(P_4)) = -1 < 0$. Auch hier ist die Hesse-Matrix indefinit.
$\Rightarrow$ Es liegt in $P_4$ ein **Sattelpunkt** vor.

**Zusammenfassung:**
- $P_1 = (\frac{\pi}{2}, 0)$: lokales Maximum
- $P_2 = (-\frac{\pi}{2}, 0)$: lokales Minimum
- $P_3 = (0, \frac{\pi}{2})$: Sattelpunkt
- $P_4 = (0, -\frac{\pi}{2})$: Sattelpunkt