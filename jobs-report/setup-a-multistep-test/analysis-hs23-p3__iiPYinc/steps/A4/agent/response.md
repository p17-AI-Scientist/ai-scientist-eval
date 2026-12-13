

Hier erfolgt die Einordnung der kritischen Punkte $P_1, \dots, P_4$ aus Aufgabe A3 unter Verwendung der Hessischen Matrix $H_f(x, y)$ aus Aufgabe A2.

Die Hessische Matrix ist gegeben durch:
$$ H_f(x, y) = \begin{pmatrix} -\sin(x) \cos(y) & -\cos(x) \sin(y) \\ -\cos(x) \sin(y) & -\sin(x) \cos(y) \end{pmatrix} $$

Für die Klassifizierung wenden wir den Zweiten-Ableitungs-Test an. Wir betrachten die Determinante $D = \det(H_f(x, y))$ und das Vorzeichen der zweiten Ableitung $f_{xx}(x, y)$ an den jeweiligen kritischen Punkten.
*   $D > 0$ und $f_{xx} > 0 \implies$ lokales Minimum
*   $D > 0$ und $f_{xx} < 0 \implies$ lokales Maximum
*   $D < 0 \implies$ Sattelpunkt

### 1. Kritischer Punkt $(\frac{\pi}{2}, 0)$
Setzen wir $x = \frac{\pi}{2}$ und $y = 0$ ein:
*   $\sin(\frac{\pi}{2}) = 1$, $\cos(\frac{\pi}{2}) = 0$
*   $\sin(0) = 0$, $\cos(0) = 1$

Einsetzen in $H_f$:
$$ H_f\left(\frac{\pi}{2}, 0\right) = \begin{pmatrix} -1 \cdot 1 & 0 \\ 0 & -1 \cdot 1 \end{pmatrix} = \begin{pmatrix} -1 & 0 \\ 0 & -1 \end{pmatrix} $$
*   Determinante: $D = (-1)(-1) - 0 = 1 > 0$.
*   $f_{xx} = -1 < 0$.

Da $D > 0$ und $f_{xx} < 0$ ist, handelt es sich um ein **lokales Maximum**.

### 2. Kritischer Punkt $(-\frac{\pi}{2}, 0)$
Setzen wir $x = -\frac{\pi}{2}$ und $y = 0$ ein:
*   $\sin(-\frac{\pi}{2}) = -1$, $\cos(-\frac{\pi}{2}) = 0$
*   $\sin(0) = 0$, $\cos(0) = 1$

Einsetzen in $H_f$:
$$ H_f\left(-\frac{\pi}{2}, 0\right) = \begin{pmatrix} -(-1) \cdot 1 & 0 \\ 0 & -(-1) \cdot 1 \end{pmatrix} = \begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix} $$
*   Determinante: $D = 1 \cdot 1 - 0 = 1 > 0$.
*   $f_{xx} = 1 > 0$.

Da $D > 0$ und $f_{xx} > 0$ ist, handelt es sich um ein **lokales Minimum**.

### 3. Kritischer Punkt $(0, \frac{\pi}{2})$
Setzen wir $x = 0$ und $y = \frac{\pi}{2}$ ein:
*   $\sin(0) = 0$, $\cos(0) = 1$
*   $\sin(\frac{\pi}{2}) = 1$, $\cos(\frac{\pi}{2}) = 0$

Einsetzen in $H_f$:
$$ H_f\left(0, \frac{\pi}{2}\right) = \begin{pmatrix} 0 \cdot 0 & -1 \cdot 1 \\ -1 \cdot 1 & 0 \cdot 0 \end{pmatrix} = \begin{pmatrix} 0 & -1 \\ -1 & 0 \end{pmatrix} $$
*   Determinante: $D = 0 \cdot 0 - (-1)(-1) = -1 < 0$.

Da $D < 0$ ist, handelt es sich um einen **Sattelpunkt**.

### 4. Kritischer Punkt $(0, -\frac{\pi}{2})$
Setzen wir $x = 0$ und $y = -\frac{\pi}{2}$ ein:
*   $\sin(0) = 0$, $\cos(0) = 1$
*   $\sin(-\frac{\pi}{2}) = -1$, $\cos(-\frac{\pi}{2}) = 0$

Einsetzen in $H_f$:
$$ H_f\left(0, -\frac{\pi}{2}\right) = \begin{pmatrix} 0 \cdot 0 & -1 \cdot (-1) \\ -1 \cdot (-1) & 0 \cdot 0 \end{pmatrix} = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix} $$
*   Determinante: $D = 0 \cdot 0 - 1 \cdot 1 = -1 < 0$.

Da $D < 0$ ist, handelt es sich um einen **Sattelpunkt**.

### Zusammenfassung
*   $\left(\frac{\pi}{2}, 0\right)$ ist ein **lokales Maximum**.
*   $\left(-\frac{\pi}{2}, 0\right)$ ist ein **lokales Minimum**.
*   $\left(0, \frac{\pi}{2}\right)$ ist ein **Sattelpunkt**.
*   $\left(0, -\frac{\pi}{2}\right)$ ist ein **Sattelpunkt**.