

# Lösung zu A2

## Zweites Taylorpolynom
Das zweite Taylorpolynom der Funktion $f(x, y) = \ln(1 + \sin(x) + y) \cdot e^{y^2}$ im Entwicklungspunkt $(0, 0)$ lautet:
$$ T_2(x, y) = x + y - \frac{1}{2}x^2 - xy - \frac{1}{2}y^2 $$

## Hessische Matrix
Die Hessische Matrix von $f$ an der Stelle $(0, 0)$ ist:
$$ H_f(0, 0) = \begin{pmatrix} -1 & -1 \\ -1 & -1 \end{pmatrix} $$

---

## Herleitung und Begründung

### 1. Berechnung der Ableitungen an $(0,0)$
Zunächst evaluieren wir die Funktion und ihre Ableitungen an der Stelle $(0,0)$, wobei $\sin(0)=0$, $\cos(0)=1$, $e^0=1$ und $\ln(1)=0$ gilt.

**Nullte Ordnung:**
$$ f(0, 0) = \ln(1 + 0 + 0) \cdot e^0 = 0 $$

**Partielle Ableitungen erster Ordnung:**
$$ f_x(x, y) = \frac{\cos(x)}{1 + \sin(x) + y} e^{y^2} \implies f_x(0, 0) = 1 $$
$$ f_y(x, y) = \frac{1}{1 + \sin(x) + y} e^{y^2} + 2y \ln(1 + \sin(x) + y) e^{y^2} \implies f_y(0, 0) = 1 $$

**Partielle Ableitungen zweiter Ordnung:**
$$ f_{xx}(x, y) = \frac{-\sin(x)(1 + \sin(x) + y) - \cos^2(x)}{(1 + \sin(x) + y)^2} e^{y^2} \implies f_{xx}(0, 0) = -1 $$
$$ f_{xy}(x, y) = \frac{-\cos(x)}{(1 + \sin(x) + y)^2} e^{y^2} + \frac{2y \cos(x)}{1 + \sin(x) + y} e^{y^2} \implies f_{xy}(0, 0) = -1 $$
$$ f_{yy}(x, y) = \frac{-1}{(1 + \sin(x) + y)^2} e^{y^2} + \frac{2y}{1 + \sin(x) + y} e^{y^2} + 2 \ln(1 + \sin(x) + y) e^{y^2} + 4y^2 \ln(1 + \sin(x) + y) e^{y^2} + \frac{4y^2}{1 + \sin(x) + y} e^{y^2} \implies f_{yy}(0, 0) = -1 $$
*(Bemerkung: Bei $f_{yy}$ gehen alle Terme außer dem ersten bei der Auswertung in $(0,0)$ gegen $0$, da sie jeweils mindestens einen Faktor $y$, $\ln(1)=0$ oder $\sin(0)=0$ enthalten.)*

### 2. Aufstellen des Taylorpolynoms
Das quadratische Taylorpolynom an der Stelle $\mathbf{a}=(0,0)$ ist definiert als:
$$ T_2(x, y) = f(\mathbf{a}) + \nabla f(\mathbf{a})^T \begin{pmatrix} x \\ y \end{pmatrix} + \frac{1}{2} \begin{pmatrix} x & y \end{pmatrix} H_f(\mathbf{a}) \begin{pmatrix} x \\ y \end{pmatrix} $$

Einsetzen der berechneten Werte:
$$ T_2(x, y) = 0 + 1 \cdot x + 1 \cdot y + \frac{1}{2} \left( (-1)x^2 + 2(-1)xy + (-1)y^2 \right) $$
$$ T_2(x, y) = x + y - \frac{1}{2}x^2 - xy - \frac{1}{2}y^2 $$

### 3. Hessische Matrix
Die Hessische Matrix fasst die zweiten Ableitungen zusammen und liefert direkt:
$$ H_f(0, 0) = \begin{pmatrix} f_{xx}(0, 0) & f_{xy}(0, 0) \\ f_{yx}(0, 0) & f_{yy}(0, 0) \end{pmatrix} = \begin{pmatrix} -1 & -1 \\ -1 & -1 \end{pmatrix} $$