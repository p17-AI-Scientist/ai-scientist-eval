

```markdown
Um die Art der kritischen Punkte zu klassifizieren, verwenden wir den Zweiten-Ableitungstest (Satz von Hesse). Sei $H_f(x, y)$ die Hessische Matrix von $f$ und $D(x, y) = \det(H_f(x, y))$ deren Determinante.

Aus Aufgabenteil A2 wissen wir, dass die Hessische Matrix gegeben ist durch:
$$ H_f(x, y) = \begin{pmatrix} -\sin(x)\cos(y) & -\cos(x)\sin(y) \\ -\cos(x)\sin(y) & -\sin(x)\cos(y) \end{pmatrix} $$

Die hinreichenden Bedingungen lauten:
1.  Ist $D(x, y) > 0$ und $f_{xx}(x, y) > 0$, so liegt ein lokales Minimum vor.
2.  Ist $D(x, y) > 0$ und $f_{xx}(x, y) < 0$, so liegt ein lokales Maximum vor.
3.  Ist $D(x, y) < 0$, so handelt es sich um einen Sattelpunkt.

Wir untersuchen nun die in Aufgabenteil A3 gefundenen kritischen Punkte.

### 1. Kritischer Punkt $P_1 = \left( -\frac{\pi}{2}, 0 \right)$

Wir berechnen die Einträge der Hessischen Matrix an der Stelle $(-\frac{\pi}{2}, 0)$:
$$ f_{xx} = -\sin(-\frac{\pi}{2})\cos(0) = -(-1)(1) = 1 $$
$$ f_{yy} = -\sin(-\frac{\pi}{2})\cos(0) = -(-1)(1) = 1 $$
$$ f_{xy} = -\cos(-\frac{\pi}{2})\sin(0) = -(0)(0) = 0 $$

Die Determinante ist:
$$ D(P_1) = (1)(1) - (0)^2 = 1 $$

Da $D(P_1) = 1 > 0$ und $f_{xx}(P_1) = 1 > 0$, ist $P_1$ ein **lokales Minimum**.

### 2. Kritischer Punkt $P_2 = \left( \frac{\pi}{2}, 0 \right)$

Wir berechnen die Einträge der Hessischen Matrix an der Stelle $(\frac{\pi}{2}, 0)$:
$$ f_{xx} = -\sin(\frac{\pi}{2})\cos(0) = -(1)(1) = -1 $$
$$ f_{yy} = -\sin(\frac{\pi}{2})\cos(0) = -(1)(1) = -1 $$
$$ f_{xy} = -\cos(\frac{\pi}{2})\sin(0) = -(0)(0) = 0 $$

Die Determinante ist:
$$ D(P_2) = (-1)(-1) - (0)^2 = 1 $$

Da $D(P_2) = 1 > 0$ und $f_{xx}(P_2) = -1 < 0$, ist $P_2$ ein **lokales Maximum**.

### 3. Kritischer Punkt $P_3 = \left( 0, -\frac{\pi}{2} \right)$

Wir berechnen die Einträge der Hessischen Matrix an der Stelle $(0, -\frac{\pi}{2})$:
$$ f_{xx} = -\sin(0)\cos(-\frac{\pi}{2}) = -(0)(0) = 0 $$
$$ f_{yy} = -\sin(0)\cos(-\frac{\pi}{2}) = 0 $$
$$ f_{xy} = -\cos(0)\sin(-\frac{\pi}{2}) = -(1)(-1) = 1 $$

Die Determinante ist:
$$ D(P_3) = (0)(0) - (1)^2 = -1 $$

Da $D(P_3) = -1 < 0$, ist $P_3$ ein **Sattelpunkt**.

### 4. Kritischer Punkt $P_4 = \left( 0, \frac{\pi}{2} \right)$

Wir berechnen die Einträge der Hessischen Matrix an der Stelle $(0, \frac{\pi}{2})$:
$$ f_{xx} = -\sin(0)\cos(\frac{\pi}{2}) = 0 $$
$$ f_{yy} = -\sin(0)\cos(\frac{\pi}{2}) = 0 $$
$$ f_{xy} = -\cos(0)\sin(\frac{\pi}{2}) = -(1)(1) = -1 $$

Die Determinante ist:
$$ D(P_4) = (0)(0) - (-1)^2 = -1 $$

Da $D(P_4) = -1 < 0$, ist $P_4$ ein **Sattelpunkt**.

### Zusammenfassung
-   $\left( -\frac{\pi}{2}, 0 \right)$: Lokales Minimum
-   $\left( \frac{\pi}{2}, 0 \right)$: Lokales Maximum
-   $\left( 0, -\frac{\pi}{2} \right)$: Sattelpunkt
-   $\left( 0, \frac{\pi}{2} \right)$: Sattelpunkt
```