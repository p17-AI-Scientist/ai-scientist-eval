

# Lösung zu Aufgabe A2

Gegeben ist die Funktion $f(x, y) = \ln(1 + \sin(x) + y) \cdot e^{y^2}$. Wir bestimmen das zweite Taylorpolynom und die Hessische Matrix von $f$ im Entwicklungspunkt $(0, 0)$.

## 1. Berechnung der partiellen Ableitungen

Wir berechnen die Funktion und ihre Ableitungen bis zur zweiten Ordnung an der Stelle $(0, 0)$.

**Funktionswert:**
$$f(0, 0) = \ln(1 + 0 + 0) \cdot e^0 = 0 \cdot 1 = 0$$

**Partielle Ableitungen erster Ordnung:**
$$f_x(x, y) = \frac{\cos(x)}{1 + \sin(x) + y} e^{y^2} \implies f_x(0, 0) = \frac{1}{1} \cdot 1 = 1$$
$$f_y(x, y) = \left( \frac{1}{1 + \sin(x) + y} + 2y \ln(1 + \sin(x) + y) \right) e^{y^2} \implies f_y(0, 0) = \frac{1}{1} \cdot 1 + 0 = 1$$

**Partielle Ableitungen zweiter Ordnung:**
Wir leiten die ersten Ableitungen weiter ab und werten an der Stelle $(0, 0)$ aus.

$$f_{xx}(x, y) = \frac{-\sin(x)(1 + \sin(x) + y) - \cos^2(x)}{(1 + \sin(x) + y)^2} e^{y^2}$$
$$\implies f_{xx}(0, 0) = \frac{0 - 1}{1} \cdot 1 = -1$$

$$f_{xy}(x, y) = \frac{\partial}{\partial y} f_x(x, y) = \frac{-\cos(x) e^{y^2}}{(1 + \sin(x) + y)^2}$$
$$\implies f_{xy}(0, 0) = \frac{-1 \cdot 1}{1} = -1$$

$$f_{yy}(x, y) = \frac{\partial}{\partial y} f_y(x, y) = \frac{\partial}{\partial y} \left[ \frac{e^{y^2}}{1 + \sin(x) + y} + 2y e^{y^2} \ln(1 + \sin(x) + y) \right]$$
Bei der Auswertung in $(0, 0)$ fallen alle Terme weg, die einen Faktor $y$ oder $\ln(1 + \sin x + y)$ enthalten. Bleibt nur die Ableitung des ersten Terms nach $y$:
$$\frac{\partial}{\partial y} \left( \frac{e^{y^2}}{1 + \sin(x) + y} \right) \bigg|_{(0,0)} = \frac{2y e^{y^2}(1+\sin x+y) - e^{y^2}}{(1+\sin x+y)^2} \bigg|_{(0,0)} = \frac{0 - 1}{1} = -1$$
$$\implies f_{yy}(0, 0) = -1$$

Nach dem Satz von Schwarz ist $f_{yx}(0, 0) = f_{xy}(0, 0) = -1$.

## 2. Das zweite Taylorpolynom

Das zweite Taylorpolynom an der Stelle $(0,0)$ ist definiert durch die Formel:
$$T_2 f(x, y) = f(0, 0) + f_x(0, 0)x + f_y(0, 0)y + \frac{1}{2} f_{xx}(0, 0)x^2 + f_{xy}(0, 0)xy + \frac{1}{2} f_{yy}(0, 0)y^2$$
Einsetzen der berechneten Koeffizienten ergibt:
$$T_2 f(x, y) = 0 + 1 \cdot x + 1 \cdot y + \frac{1}{2}(-1)x^2 + (-1)xy + \frac{1}{2}(-1)y^2$$
$$T_2 f(x, y) = x + y - \frac{1}{2}x^2 - xy - \frac{1}{2}y^2$$

## 3. Die Hessische Matrix

Die Hessische Matrix von $f$ an der Stelle $(0, 0)$ setzt sich aus den zweiten Ableitungen zusammen:
$$H f(0, 0) = \begin{pmatrix} f_{xx}(0, 0) & f_{xy}(0, 0) \\ f_{yx}(0, 0) & f_{yy}(0, 0) \end{pmatrix} = \begin{pmatrix} -1 & -1 \\ -1 & -1 \end{pmatrix}$$

\textbf{Endergebnis:}
$$T_2 f(x, y) = x + y - \frac{1}{2}x^2 - xy - \frac{1}{2}y^2, \quad H f(0, 0) = \begin{pmatrix} -1 & -1 \\ -1 & -1 \end{pmatrix}$$