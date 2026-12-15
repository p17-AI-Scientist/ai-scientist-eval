# Earlier parts of this exam question

This question has earlier parts, already answered. The parts below were judged relevant to the part you are answering now. Each gives that part's question and the answer that was submitted for it. The problem setup they establish applies to your part too. Earlier parts not shown were judged irrelevant; do not assume they did not exist.

## Earlier part 1

You are taking a written university "Analysis" exam.

# Problem 6 (7 points)

## Problem context

Sei $f: \mathbb{R}^2 \to \mathbb{R}$ die Funktion
$$f(x, y) = e^{\sin(x) + y^2}.$$

## Question A1 (2 points)

Bestimmen Sie das dritte Taylorpolynom von $f$ bei $(0, 0)$.

## How to submit

Write your complete answer to `/app/answers/A1.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 1

# Lösung: Drittes Taylorpolynom von $f(x,y) = e^{\sin(x) + y^2}$ bei $(0,0)$

## Ziel

Wir bestimmen das dritte Taylorpolynom von $f: \mathbb{R}^2 \to \mathbb{R}$ mit
$$f(x,y) = e^{\sin(x) + y^2}$$
im Entwicklungspunkt $(0,0)$.

Allgemein lautet das dritte Taylorpolynom von $f$ bei $(0,0)$:

$$T_3(x,y) = \sum_{k=0}^{3} \frac{1}{k!} \sum_{j=0}^{k} \binom{k}{j}
\frac{\partial^k f}{\partial x^{\,j}\,\partial y^{\,k-j}}(0,0) \, x^{\,j} y^{\,k-j}.$$

Explizit aufgeschrieben:

$$\begin{aligned}
T_3(x,y) &= f(0,0) \\
&\; + f_x(0,0)\,x + f_y(0,0)\,y \\
&\; + \frac{1}{2}\Bigl(f_{xx}(0,0)\,x^2 + 2f_{xy}(0,0)\,xy + f_{yy}(0,0)\,y^2\Bigr) \\
&\; + \frac{1}{6}\Bigl(f_{xxx}(0,0)\,x^3 + 3f_{xxy}(0,0)\,x^2y + 3f_{xyy}(0,0)\,xy^2 + f_{yyy}(0,0)\,y^3\Bigr).
\end{aligned}$$

Wir berechnen alle partiellen Ableitungen an der Stelle $(0,0)$.

---

## Schritt 1: Der Funktionswert bei $(0,0)$

$$f(0,0) = e^{\sin(0) + 0^2} = e^0 = 1.$$

---

## Schritt 2: Partielle Ableitungen erster Ordnung

Wir setzen $u(x,y) = \sin(x) + y^2$, sodass $f(x,y) = e^{u(x,y)}$ gilt.

Nach der Kettenregel:

$$f_x(x,y) = e^{u(x,y)} \cdot \cos(x) = e^{\sin(x) + y^2}\cos(x),$$
$$f_y(x,y) = e^{u(x,y)} \cdot 2y = e^{\sin(x) + y^2}\cdot 2y.$$

Ausgewertet bei $(0,0)$:

$$f_x(0,0) = e^{0} \cdot \cos(0) = 1 \cdot 1 = 1,$$
$$f_y(0,0) = e^{0} \cdot 0 = 0.$$

---

## Schritt 3: Partielle Ableitungen zweiter Ordnung

### $f_{xx}$:
$$f_{xx}(x,y) = \frac{\partial}{\partial x}\Bigl(e^{\sin(x)+y^2}\cos(x)\Bigr)$$
$$= e^{\sin(x)+y^2}\cos(x) \cdot \cos(x) + e^{\sin(x)+y^2}\cdot(-\sin(x))$$
$$= e^{\sin(x)+y^2}\bigl(\cos^2(x) - \sin(x)\bigr).$$

Bei $(0,0)$:
$$f_{xx}(0,0) = 1 \cdot (1 - 0) = 1.$$

### $f_{xy}$:
$$f_{xy}(x,y) = \frac{\partial}{\partial y}\Bigl(e^{\sin(x)+y^2}\cos(x)\Bigr)$$
$$= e^{\sin(x)+y^2}\cdot 2y \cdot \cos(x).$$

Bei $(0,0)$:
$$f_{xy}(0,0) = 1 \cdot 0 \cdot 1 = 0.$$

### $f_{yy}$:
$$f_{yy}(x,y) = \frac{\partial}{\partial y}\Bigl(e^{\sin(x)+y^2}\cdot 2y\Bigr)$$
$$= e^{\sin(x)+y^2}\cdot 2y \cdot 2y + e^{\sin(x)+y^2}\cdot 2$$
$$= e^{\sin(x)+y^2}\bigl(4y^2 + 2\bigr).$$

Bei $(0,0)$:
$$f_{yy}(0,0) = 1 \cdot (0 + 2) = 2.$$

---

## Schritt 4: Partielle Ableitungen dritter Ordnung

### $f_{xxx}$:
$$f_{xxx}(x,y) = \frac{\partial}{\partial x}\Bigl[e^{\sin(x)+y^2}\bigl(\cos^2(x) - \sin(x)\bigr)\Bigr]$$
$$= e^{\sin(x)+y^2}\cos(x)\bigl(\cos^2(x) - \sin(x)\bigr) + e^{\sin(x)+y^2}\bigl(-2\sin(x)\cos(x) - \cos(x)\bigr)$$
$$= e^{\sin(x)+y^2}\Bigl[\cos^3(x) - \sin(x)\cos(x) - 2\sin(x)\cos(x) - \cos(x)\Bigr]$$
$$= e^{\sin(x)+y^2}\Bigl[\cos^3(x) - 3\sin(x)\cos(x) - \cos(x)\Bigr].$$

Bei $(0,0)$:
$$f_{xxx}(0,0) = 1 \cdot (1 - 0 - 1) = 0.$$

### $f_{xxy}$:
$$f_{xxy}(x,y) = \frac{\partial}{\partial y}\Bigl[e^{\sin(x)+y^2}\bigl(\cos^2(x) - \sin(x)\bigr)\Bigr]$$
$$= e^{\sin(x)+y^2}\cdot 2y \cdot \bigl(\cos^2(x) - \sin(x)\bigr).$$

Bei $(0,0)$:
$$f_{xxy}(0,0) = 1 \cdot 0 \cdot 1 = 0.$$

### $f_{xyy}$:
Zunächst $f_{xy}(x,y) = e^{\sin(x)+y^2}\cdot 2y \cdot \cos(x)$. Dann:

$$f_{xyy}(x,y) = \frac{\partial}{\partial y}\Bigl[e^{\sin(x)+y^2}\cdot 2y \cdot \cos(x)\Bigr]$$
$$= e^{\sin(x)+y^2}\cdot 2y \cdot 2y \cdot \cos(x) + e^{\sin(x)+y^2}\cdot 2 \cdot \cos(x)$$
$$= e^{\sin(x)+y^2}\cos(x)\bigl(4y^2 + 2\bigr).$$

Bei $(0,0)$:
$$f_{xyy}(0,0) = 1 \cdot 1 \cdot (0 + 2) = 2.$$

### $f_{yyy}$:
Aus $f_{yy}(x,y) = e^{\sin(x)+y^2}\bigl(4y^2 + 2\bigr)$:

$$f_{yyy}(x,y) = e^{\sin(x)+y^2}\cdot 2y \cdot \bigl(4y^2 + 2\bigr) + e^{\sin(x)+y^2}\cdot 8y$$
$$= e^{\sin(x)+y^2}\bigl(8y^3 + 4y + 8y\bigr) = e^{\sin(x)+y^2}\bigl(8y^3 + 12y\bigr).$$

Bei $(0,0)$:
$$f_{yyy}(0,0) = 1 \cdot (0 + 0) = 0.$$

---

## Schritt 5: Zusammenfassung der Ableitungen bei $(0,0)$

| Ableitung | Wert |
|-----------|------|
| $f(0,0)$ | $1$ |
| $f_x(0,0)$ | $1$ |
| $f_y(0,0)$ | $0$ |
| $f_{xx}(0,0)$ | $1$ |
| $f_{xy}(0,0)$ | $0$ |
| $f_{yy}(0,0)$ | $2$ |
| $f_{xxx}(0,0)$ | $0$ |
| $f_{xxy}(0,0)$ | $0$ |
| $f_{xyy}(0,0)$ | $2$ |
| $f_{yyy}(0,0)$ | $0$ |

---

## Schritt 6: Einsetzen in die Taylorformel

$$\begin{aligned}
T_3(x,y) &= 1 \\
&\; + 1 \cdot x + 0 \cdot y \\
&\; + \frac{1}{2}\Bigl(1 \cdot x^2 + 2 \cdot 0 \cdot xy + 2 \cdot y^2\Bigr) \\
&\; + \frac{1}{6}\Bigl(0 \cdot x^3 + 3 \cdot 0 \cdot x^2y + 3 \cdot 2 \cdot xy^2 + 0 \cdot y^3\Bigr) \\[4pt]
&= 1 + x + \frac{x^2}{2} + y^2 + xy^2.
\end{aligned}$$

---

## Ergebnis

$$\boxed{T_3(x,y) = 1 + x + \frac{1}{2}\,x^2 + y^2 + x\,y^2}$$

### Alternativbegründung (Reihenentwicklung)

Alternativ kann man die Komposition von Reihen verwenden:
$$\sin(x) = x - \frac{x^3}{6} + O(x^5),$$
$$\sin(x) + y^2 = x + y^2 - \frac{x^3}{6} + O(\|(x,y)\|^5),$$
$$e^u = 1 + u + \frac{u^2}{2!} + \frac{u^3}{3!} + O(u^4).$$

Mit $u = x + y^2 - \dfrac{x^3}{6}$ ergibt sich bis zum Grad 3:
$$u^2 = x^2 + 2xy^2 + O(4), \qquad u^3 = x^3 + O(4).$$

Damit:
$$\begin{aligned}
f(x,y) &= 1 + \Bigl(x + y^2 - \frac{x^3}{6}\Bigr) + \frac{x^2 + 2xy^2}{2} + \frac{x^3}{6} + O(4) \\
&= 1 + x + y^2 + \frac{x^2}{2} + xy^2 + \underbrace{\Bigl(-\frac{x^3}{6} + \frac{x^3}{6}\Bigr)}_{=\,0} + O(4) \\
&= 1 + x + \frac{x^2}{2} + y^2 + xy^2 + O\bigl(\|(x,y)\|^4\bigr).
\end{aligned}$$

Das liefert dasselbe Ergebnis:
$$\boxed{T_3(x,y) = 1 + x + \frac{1}{2}\,x^2 + y^2 + x\,y^2}.$$

## Earlier part 2

## Question A2 (1 point)

Bestimmen Sie die Jacobimatrix von $f$ für alle $(x, y) \in \mathbb{R}^2$.

## How to submit

Write your complete answer to `/app/answers/A2.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 2

# Lösung: Jacobimatrix von $f(x,y) = e^{\sin(x) + y^2}$

## Gegeben

Die Funktion $f: \mathbb{R}^2 \to \mathbb{R}$ ist definiert durch
$$f(x, y) = e^{\sin(x) + y^2}.$$

## Gesucht

Die Jacobimatrix $J_f(x, y)$ für alle $(x, y) \in \mathbb{R}^2$.

---

## Lösung

Da $f$ eine skalare Funktion ($\mathbb{R}^2 \to \mathbb{R}$) ist, besteht die Jacobimatrix aus den ersten partiellen Ableitungen und hat die Form einer $1 \times 2$-Matrix (Zeilenvektor):

$$J_f(x, y) = \begin{pmatrix} \dfrac{\partial f}{\partial x}(x, y) & \dfrac{\partial f}{\partial y}(x, y) \end{pmatrix}.$$

### Schritt 1: Partielle Ableitung nach $x$

Mit der Kettenregel, mit $u(x, y) = \sin(x) + y^2$, also $f(x, y) = e^{u(x, y)}$:

$$\frac{\partial f}{\partial x}(x, y) = e^{u(x, y)} \cdot \frac{\partial u}{\partial x}(x, y).$$

Es gilt $\dfrac{\partial u}{\partial x}(x, y) = \cos(x)$, denn $y^2$ ist bei der partiellen Ableitung nach $x$ konstant. Somit:

$$\frac{\partial f}{\partial x}(x, y) = e^{\sin(x) + y^2} \cdot \cos(x).$$

### Schritt 2: Partielle Ableitung nach $y$

Analog mit der Kettenregel:

$$\frac{\partial f}{\partial y}(x, y) = e^{u(x, y)} \cdot \frac{\partial u}{\partial y}(x, y).$$

Es gilt $\dfrac{\partial u}{\partial y}(x, y) = 2y$, denn $\sin(x)$ ist bei der partiellen Ableitung nach $y$ konstant. Somit:

$$\frac{\partial f}{\partial y}(x, y) = e^{\sin(x) + y^2} \cdot 2y.$$

### Schritt 3: Die Jacobimatrix

Zusammengesetzt ergibt sich die Jacobimatrix:

$$\boxed{J_f(x, y) = \begin{pmatrix} e^{\sin(x) + y^2} \cos(x) & 2y \, e^{\sin(x) + y^2} \end{pmatrix}}.$$

---

## Alternative Schreibweise

Faktorisiert lässt sich die Jacobimatrix auch schreiben als:

$$J_f(x, y) = e^{\sin(x) + y^2} \cdot \begin{pmatrix} \cos(x) & 2y \end{pmatrix}.$$

Da $e^{\sin(x) + y^2} > 0$ für alle $(x, y) \in \mathbb{R}^2$, ist die Jacobimatrix überall definiert (was zu erwarten ist, da $f$ auf ganz $\mathbb{R}^2$ glatt ($C^\infty$) ist).
