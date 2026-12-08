

Zur Klassifikation der kritischen Punkte verwenden wir die Hessische Matrix $H_f(x,y)$, die in der vorherigen Teilaufgabe bestimmt wurde.

Die Hessische Matrix lautet:
$$ H_f(x, y) = \begin{pmatrix} -\sin(x) \cos(y) & -\cos(x) \sin(y) \\ -\cos(x) \sin(y) & -\sin(x) \cos(y) \end{pmatrix} $$

Wir wenden den Hesse-Test für jeden der vier kritischen Punkte an. Die Kriterien sind:
- Ist die Determinante $D = \det(H_f) > 0$ und $f_{xx} > 0$, so liegt ein lokales Minimum vor.
- Ist die Determinante $D = \det(H_f) > 0$ und $f_{xx} < 0$, so liegt ein lokales Maximum vor.
- Ist die Determinante $D = \det(H_f) < 0$, so liegt ein Sattelpunkt vor.

**1. Kritischer Punkt $P_1(\frac{\pi}{2}, 0)$**

Einsetzen von $x = \frac{\pi}{2}$ und $y = 0$ in die Hessische Matrix:
$$ H_f\left(\frac{\pi}{2}, 0\right) = \begin{pmatrix} -1 \cdot 1 & 0 \cdot 0 \\ 0 \cdot 0 & -1 \cdot 1 \end{pmatrix} = \begin{pmatrix} -1 & 0 \\ 0 & -1 \end{pmatrix} $$

Die Determinante beträgt $D = (-1)(-1) - 0 = 1$.
Da $D > 0$ und $f_{xx} = -1 < 0$ ist, ist die Hessische Matrix negativ definit.
**Ergebnis:** Bei $P_1(\frac{\pi}{2}, 0)$ liegt ein **lokales Maximum** vor.

**2. Kritischer Punkt $P_2(-\frac{\pi}{2}, 0)$**

Einsetzen von $x = -\frac{\pi}{2}$ und $y = 0$ in die Hessische Matrix:
$$ H_f\left(-\frac{\pi}{2}, 0\right) = \begin{pmatrix} -(-1) \cdot 1 & 0 \cdot 0 \\ 0 \cdot 0 & -(-1) \cdot 1 \end{pmatrix} = \begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix} $$

Die Determinante beträgt $D = 1 \cdot 1 - 0 = 1$.
Da $D > 0$ und $f_{xx} = 1 > 0$ ist, ist die Hessische Matrix positiv definit.
**Ergebnis:** Bei $P_2(-\frac{\pi}{2}, 0)$ liegt ein **lokales Minimum** vor.

**3. Kritischer Punkt $P_3(0, \frac{\pi}{2})$**

Einsetzen von $x = 0$ und $y = \frac{\pi}{2}$ in die Hessische Matrix:
$$ H_f\left(0, \frac{\pi}{2}\right) = \begin{pmatrix} -0 \cdot 0 & -1 \cdot 1 \\ -1 \cdot 1 & -0 \cdot 0 \end{pmatrix} = \begin{pmatrix} 0 & -1 \\ -1 & 0 \end{pmatrix} $$

Die Determinante beträgt $D = 0 \cdot 0 - (-1)(-1) = -1$.
Da $D < 0$ ist, ist die Hessische Matrix indefinit.
**Ergebnis:** Bei $P_3(0, \frac{\pi}{2})$ liegt ein **Sattelpunkt** vor.

**4. Kritischer Punkt $P_4(0, -\frac{\pi}{2})$**

Einsetzen von $x = 0$ und $y = -\frac{\pi}{2}$ in die Hessische Matrix:
$$ H_f\left(0, -\frac{\pi}{2}\right) = \begin{pmatrix} -0 \cdot 0 & -1 \cdot (-1) \\ -1 \cdot (-1) & -0 \cdot 0 \end{pmatrix} = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix} $$

Die Determinante beträgt $D = 0 \cdot 0 - 1 \cdot 1 = -1$.
Da $D < 0$ ist, ist die Hessische Matrix indefinit.
**Ergebnis:** Bei $P_4(0, -\frac{\pi}{2})$ liegt ein **Sattelpunkt** vor.