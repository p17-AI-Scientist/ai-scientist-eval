

# Lösung zu A3

## Maximale Wert
Der maximale Wert, den die Funktion $f(x, y) = x + y$ auf der Ellipse $x^2 + \frac{1}{3}y^2 = 1$ annimmt, beträgt:
$$ 2 $$

## Herleitung und Begründung

### 1. Formulierung als eingeschränktes Optimierungsproblem
Gegeben ist die stetige Funktion $f: \mathbb{R}^2 \to \mathbb{R}$ mit $f(x,y) = x + y$ und die Menge $M = \{(x,y) \in \mathbb{R}^2 \mid x^2 + \frac{1}{3}y^2 = 1\}$. Die Menge $M$ ist als abgeschlossene und beschränkte Teilmenge von $\mathbb{R}^2$ kompakt. Nach dem Satz vom Minimum und Maximum nimmt $f$ auf $M$ ein globales Maximum und Minimum an.

Wir verwenden die Methode der Lagrange-Multiplikatoren. Sei $g(x,y) = x^2 + \frac{1}{3}y^2 - 1$. Die Gradienten sind:
$$ \nabla f(x,y) = \begin{pmatrix} 1 \\ 1 \end{pmatrix}, \quad \nabla g(x,y) = \begin{pmatrix} 2x \\ \frac{2}{3}y \end{pmatrix} $$
Der Constraint-Gradient $\nabla g(x,y)$ verschwindet nur im Ursprung $(0,0)$, welcher nicht auf der Ellipse liegt. Daher sind die Regularitätsvoraussetzungen (LICQ) auf $M$ überall erfüllt, und jedes Extremum muss die Lagrange-Bedingung $\nabla f = \lambda \nabla g$ für ein $\lambda \in \mathbb{R}$ erfüllen.

### 2. Lösen des Lagrange-Systems
Das Gleichungssystem lautet:
1. $1 = \lambda \cdot 2x \implies x = \frac{1}{2\lambda}$
2. $1 = \lambda \cdot \frac{2}{3}y \implies y = \frac{3}{2\lambda}$
3. $x^2 + \frac{1}{3}y^2 = 1$

Einsetzen von $x$ und $y$ aus (1) und (2) in (3):
$$ \left(\frac{1}{2\lambda}\right)^2 + \frac{1}{3}\left(\frac{3}{2\lambda}\right)^2 = 1 $$
$$ \frac{1}{4\lambda^2} + \frac{1}{3} \cdot \frac{9}{4\lambda^2} = 1 $$
$$ \frac{1}{4\lambda^2} + \frac{3}{4\lambda^2} = 1 \implies \frac{4}{4\lambda^2} = 1 \implies \frac{1}{\lambda^2} = 1 $$
Daraus folgt $\lambda = 1$ oder $\lambda = -1$.

- Für $\lambda = 1$: $x = \frac{1}{2}$, $y = \frac{3}{2}$
- Für $\lambda = -1$: $x = -\frac{1}{2}$, $y = -\frac{3}{2}$

### 3. Auswertung und Schlussfolgerung
Wir berechnen $f$ an den kritischen Stellen:
$$ f\left(\frac{1}{2}, \frac{3}{2}\right) = \frac{1}{2} + \frac{3}{2} = 2 $$
$$ f\left(-\frac{1}{2}, -\frac{3}{2}\right) = -\frac{1}{2} - \frac{3}{2} = -2 $$

Da $f$ auf der kompakten Menge $M$ ein Maximum annimmt und die Lagrange-Bedingung notwendig ist, muss das Maximum an einer dieser Stellen liegen. Der größere der beiden Werte ist $2$.

Somit ist der gesuchte maximale Wert $\boxed{2}$.