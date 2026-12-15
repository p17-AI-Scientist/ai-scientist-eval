# Earlier parts of this exam question

This question has earlier parts, already answered. The parts below were judged relevant to the part you are answering now. Each gives that part's question and the answer that was submitted for it. The problem setup they establish applies to your part too. Earlier parts not shown were judged irrelevant; do not assume they did not exist.

## Earlier part 1

You are taking a written university "Analysis" exam.

# Problem 4 (7 points)

## Problem context

Sei $F: \mathbb{R}^3 \to \mathbb{R}^3$ das Vektorfeld
$$F(x, y, z) = \left( yz - \log(z^2 + 1)\sin(x), \quad xz, \quad xy + 3y + \frac{2z\cos(x)}{z^2 + 1} \right).$$

## Question A1 (2 points)

Zeigen Sie, dass $F$ nicht konservativ ist.

## How to submit

Write your complete answer to `/app/answers/A1.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 1

# Problem 4, Question A1: Showing $F$ is Not Conservative

## Definition and Criterion

Eine Vektorfield $F: \mathbb{R}^3 \to \mathbb{R}^3$ ist genau dann **konservativ**, wenn es ein
skalares Potential $\varphi \in C^1(\mathbb{R}^3)$ gibt mit $F = \nabla \varphi$.
Eine notwendige Bedingung dafür ist, dass die Rotation von $F$ identisch verschwindet, also

$$\operatorname{rot} F = \nabla \times F = \begin{pmatrix} 0 \\ 0 \\ 0 \end{pmatrix} \quad \text{auf ganz } \mathbb{R}^3.$$

(Wir verwenden die Notation $\operatorname{rot} F$ für die Rotation bzw. das Rotationssymbol $\nabla \times F$.)
Da die Komponentenfunktionen von $F$ auf ganz $\mathbb{R}^3$ stetig differenzierbar sind ($C^1$), gilt die
Standardcharakterisierung: Falls $\operatorname{rot} F \neq \vec{0}$ an irgendeiner Stelle, so ist $F$ nicht konservativ.

## Komponenten von $F$

Sei

$$F(x, y, z) = \bigl(F_1(x, y, z), \; F_2(x, y, z), \; F_3(x, y, z)\bigr)$$

mit

$$\begin{aligned}
F_1(x, y, z) &= yz - \log(z^2 + 1)\,\sin(x), \\
F_2(x, y, z) &= xz, \\
F_3(x, y, z) &= xy + 3y + \frac{2z\cos(x)}{z^2 + 1}.
\end{aligned}$$

## Berechnung der Rotation

Die Rotation $\nabla \times F$ hat die Komponenten

$$\nabla \times F = \begin{pmatrix}
\dfrac{\partial F_3}{\partial y} - \dfrac{\partial F_2}{\partial z} \\[2ex]
\dfrac{\partial F_1}{\partial z} - \dfrac{\partial F_3}{\partial x} \\[2ex]
\dfrac{\partial F_2}{\partial x} - \dfrac{\partial F_1}{\partial y}
\end{pmatrix}.$$

### Erste Komponente ($\mathbf{e}_1$-Richtung)

$$\begin{aligned}
\frac{\partial F_3}{\partial y}
&= \frac{\partial}{\partial y}\left(xy + 3y + \frac{2z\cos(x)}{z^2 + 1}\right) \\
&= x + 3,
\end{aligned}$$

da der Term $\frac{2z\cos(x)}{z^2 + 1}$ nicht von $y$ abhängt.

$$\begin{aligned}
\frac{\partial F_2}{\partial z}
&= \frac{\partial}{\partial z}(xz) \\
&= x.
\end{aligned}$$

Somit ist

$$\frac{\partial F_3}{\partial y} - \frac{\partial F_2}{\partial z} = (x + 3) - x = 3.$$

### Zweite Komponente ($\mathbf{e}_2$-Richtung)

$$\begin{aligned}
\frac{\partial F_1}{\partial z}
&= \frac{\partial}{\partial z}\left(yz - \log(z^2 + 1)\,\sin(x)\right) \\
&= y - \sin(x)\,\frac{2z}{z^2 + 1},
\end{aligned}$$

und

$$\begin{aligned}
\frac{\partial F_3}{\partial x}
&= \frac{\partial}{\partial x}\left(xy + 3y + \frac{2z\cos(x)}{z^2 + 1}\right) \\
&= y + \frac{2z}{z^2 + 1}\,(-\sin(x)) \\
&= y - \frac{2z\sin(x)}{z^2 + 1}.
\end{aligned}$$

Somit ist

$$\frac{\partial F_1}{\partial z} - \frac{\partial F_3}{\partial x}
= \left(y - \frac{2z\sin(x)}{z^2 + 1}\right) - \left(y - \frac{2z\sin(x)}{z^2 + 1}\right) = 0.$$

### Dritte Komponente ($\mathbf{e}_3$-Richtung)

$$\begin{aligned}
\frac{\partial F_2}{\partial x}
&= \frac{\partial}{\partial x}(xz) \\
&= z,
\end{aligned}$$

und

$$\begin{aligned}
\frac{\partial F_1}{\partial y}
&= \frac{\partial}{\partial y}\left(yz - \log(z^2 + 1)\,\sin(x)\right) \\
&= z,
\end{aligned}$$

da der Term $-\log(z^2 + 1)\,\sin(x)$ nicht von $y$ abhängt.

Somit ist

$$\frac{\partial F_2}{\partial x} - \frac{\partial F_1}{\partial y} = z - z = 0.$$

## Ergebnis

Wir erhalten also

$$\nabla \times F = \begin{pmatrix} 3 \\ 0 \\ 0 \end{pmatrix}.$$

Die Rotation von $F$ ist der konstante Vektor $(3, 0, 0)^\top \neq \vec{0}$.
Da die Rotation nicht identisch verschwindet, ist $F$ **nicht konservativ**.

$\square$

## Earlier part 2

## Question A2 (1 point)

Sei $G: \mathbb{R}^3 \to \mathbb{R}^3$ das Vektorfeld $G(x, y, z) = (0, z, 0)$. Finden Sie ein $\lambda \in \mathbb{R}$, sodass $H = F + \lambda G$ konservativ ist.

## How to submit

Write your complete answer to `/app/answers/A2.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 2

# Problem 4, Question A2: Finding $\lambda$ so that $H = F + \lambda G$ is Conservative

## Ansatz

Sei $G(x, y, z) = (0, z, 0)^\top$ und $H = F + \lambda G$ mit einem noch zu bestimmenden $\lambda \in \mathbb{R}$.

Da die Rotation ein linearer Operator ist, gilt:

$$\operatorname{rot} H = \operatorname{rot} F + \lambda \cdot \operatorname{rot} G.$$

Aus Aufgabe A1 wissen wir bereits:

$$\operatorname{rot} F = \begin{pmatrix} 3 \\ 0 \\ 0 \end{pmatrix}.$$

Es genügt nun, $\operatorname{rot} G$ zu berechnen und dann das $\lambda$ so zu wählen, dass $\operatorname{rot} H = \vec{0}$.

Da das Definitionsbereich $\mathbb{R}^3$ wegzusammenhängend (sogar sternförmig) ist, ist die Bedingung $\operatorname{rot} H = \vec{0}$ nicht nur notwendig, sondern auch hinreichend dafür, dass $H$ ein Potential besitzt (und somit konservativ ist).

---

## Berechnung von $\operatorname{rot} G$

Die Komponenten von $G = (G_1, G_2, G_3)^\top$ sind $G_1 = 0$, $G_2 = z$, $G_3 = 0$. Die Rotation berechnet sich zu:

$$\operatorname{rot} G = \nabla \times G = \begin{pmatrix}
\dfrac{\partial G_3}{\partial y} - \dfrac{\partial G_2}{\partial z} \\[2ex]
\dfrac{\partial G_1}{\partial z} - \dfrac{\partial G_3}{\partial x} \\[2ex]
\dfrac{\partial G_2}{\partial x} - \dfrac{\partial G_1}{\partial y}
\end{pmatrix}.$$

### Erstes Element

$$\frac{\partial G_3}{\partial y} = \frac{\partial}{\partial y}(0) = 0, \qquad
\frac{\partial G_2}{\partial z} = \frac{\partial}{\partial z}(z) = 1.$$

Somit:

$$\frac{\partial G_3}{\partial y} - \frac{\partial G_2}{\partial z} = 0 - 1 = -1.$$

### Zweites Element

$$\frac{\partial G_1}{\partial z} = \frac{\partial}{\partial z}(0) = 0, \qquad
\frac{\partial G_3}{\partial x} = \frac{\partial}{\partial x}(0) = 0.$$

Somit:

$$\frac{\partial G_1}{\partial z} - \frac{\partial G_3}{\partial x} = 0 - 0 = 0.$$

### Drittes Element

$$\frac{\partial G_2}{\partial x} = \frac{\partial}{\partial x}(z) = 0, \qquad
\frac{\partial G_1}{\partial y} = \frac{\partial}{\partial y}(0) = 0.$$

Somit:

$$\frac{\partial G_2}{\partial x} - \frac{\partial G_1}{\partial y} = 0 - 0 = 0.$$

Wir erhalten also:

$$\operatorname{rot} G = \begin{pmatrix} -1 \\ 0 \\ 0 \end{pmatrix}.$$

---

## Bestimmung von $\lambda$

Mittels Linearität der Rotation folgt:

$$\operatorname{rot} H = \operatorname{rot} F + \lambda \cdot \operatorname{rot} G
= \begin{pmatrix} 3 \\ 0 \\ 0 \end{pmatrix} + \lambda \begin{pmatrix} -1 \\ 0 \\ 0 \end{pmatrix}
= \begin{pmatrix} 3 - \lambda \\ 0 \\ 0 \end{pmatrix}.$$

Für Konservativität muss $\operatorname{rot} H = \vec{0}$ gelten, also insbesondere:

$$3 - \lambda = 0 \quad \implies \quad \lambda = 3.$$

---

## Bestätigung durch explizites Potential

Zur Verifikation konstruieren wir ein Potential $\varphi$ für $H$ mit $\lambda = 3$. Dann ist

$$H(x, y, z) = \begin{pmatrix}
yz - \log(z^2 + 1)\,\sin(x) \\
xz + 3z \\
xy + 3y + \dfrac{2z\cos(x)}{z^2 + 1}
\end{pmatrix}.$$

Wir integrieren die erste Komponente nach $x$:

$$\varphi(x, y, z) = \int \bigl(yz - \log(z^2 + 1)\,\sin(x)\bigr)\,dx
= xyz + \log(z^2 + 1)\,\cos(x) + C(y, z),$$

wobei $C$ eine beliebige Funktion von $y$ und $z$ ist.

Bestimmung von $C$ durch die zweite Komponente:

$$\frac{\partial \varphi}{\partial y} = xz + \frac{\partial C}{\partial y}
\stackrel{!}{=} xz + 3z \quad \implies \quad \frac{\partial C}{\partial y} = 3z.$$

Integrations nach $y$ ergibt $C(y, z) = 3yz + D(z)$, also:

$$\varphi(x, y, z) = xyz + \log(z^2 + 1)\,\cos(x) + 3yz + D(z).$$

Bestimmung von $D$ durch die dritte Komponente:

$$\frac{\partial \varphi}{\partial z} = xy + \frac{2z}{z^2 + 1}\,\cos(x) + 3y + D'(z)
\stackrel{!}{=} xy + 3y + \frac{2z\cos(x)}{z^2 + 1}.$$

Daraus folgt $D'(z) = 0$, also $D(z) = \text{const}$.

Ein konkretes Potential ist somit:

$$\boxed{\ \varphi(x, y, z) = xyz + \log(z^2 + 1)\,\cos(x) + 3yz\ }.$$

Man bestätigt leicht $\nabla \varphi = H$, was die Richtigkeit von $\lambda = 3$ bestätigt.

---

## Ergebnis

$$\boxed{\ \lambda = 3\ }$$

Damit ist $H = F + 3G$ ein konservatives Vektorfeld.

$\square$

## Earlier part 3

## Question A3 (2 points)

Finden Sie ein Potential $g: \mathbb{R}^3 \to \mathbb{R}$ für $H$.

## How to submit

Write your complete answer to `/app/answers/A3.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 3

# Problem 4, Question A3: Finding a Potential $g$ for $H$

## Setup

Aus den vorangehenden Aufgaben A1 und A2 kennen wir:

- Das Vektorfeld $F(x, y, z) = \left(yz - \log(z^2 + 1)\sin(x),\ xz,\ xy + 3y + \dfrac{2z\cos(x)}{z^2 + 1}\right)$
- Das Vektorfeld $G(x, y, z) = (0, z, 0)^\top$
- Den Parameter $\lambda = 3$, sodass $H = F + \lambda G$ ein konservatives Vektorfeld ist.

Somit ist

$$H(x, y, z) = \begin{pmatrix}
H_1(x, y, z) \\[1ex]
H_2(x, y, z) \\[1ex]
H_3(x, y, z)
\end{pmatrix} = \begin{pmatrix}
yz - \log(z^2 + 1)\,\sin(x) \\
xz + 3z \\
xy + 3y + \dfrac{2z\cos(x)}{z^2 + 1}
\end{pmatrix}.$$

Da $H$ auf dem wegzusammenhängenden Definitionsbereich $\mathbb{R}^3$ definiert ist und (aus A2) $\operatorname{rot} H = \vec{0}$ gilt, existiert ein Potential $g \in C^1(\mathbb{R}^3)$ mit $\nabla g = H$. Wir bestimmen $g$ durch schrittweises Integrieren.

---

## Schritt 1: Integration der ersten Komponente nach $x$

Aus $\dfrac{\partial g}{\partial x} = H_1 = yz - \log(z^2 + 1)\,\sin(x)$ folgt durch Integration nach $x$:

$$g(x, y, z) = \int \left(yz - \log(z^2 + 1)\,\sin(x)\right)\,dx = xyz + \log(z^2 + 1)\,\cos(x) + C(y, z),$$

wobei $C(y, z)$ eine noch zu bestimmende Integrationskonstante ist, die von $y$ und $z$ abhängen darf.

---

## Schritt 2: Bestimmung von $C(y, z)$ über die zweite Komponente

Es muss gelten $\dfrac{\partial g}{\partial y} = H_2 = xz + 3z$. Wir berechnen:

$$\frac{\partial g}{\partial y} = \frac{\partial}{\partial y}\left(xyz + \log(z^2 + 1)\,\cos(x) + C(y, z)\right) = xz + \frac{\partial C}{\partial y}(y, z).$$

Setzt man dies gleich $H_2$, so erhält man:

$$xz + \frac{\partial C}{\partial y}(y, z) = xz + 3z \quad \implies \quad \frac{\partial C}{\partial y}(y, z) = 3z.$$

Integration nach $y$ ergibt:

$$C(y, z) = 3yz + D(z),$$

wobei $D(z)$ eine noch zu bestimmende Funktion nur von $z$ ist. Damit lautet das Potential bisher:

$$g(x, y, z) = xyz + \log(z^2 + 1)\,\cos(x) + 3yz + D(z).$$

---

## Schritt 3: Bestimmung von $D(z)$ über die dritte Komponente

Es muss gelten $\dfrac{\partial g}{\partial z} = H_3 = xy + 3y + \dfrac{2z\cos(x)}{z^2 + 1}$. Wir berechnen:

$$\begin{aligned}
\frac{\partial g}{\partial z}
&= \frac{\partial}{\partial z}\left(xyz + \log(z^2 + 1)\,\cos(x) + 3yz + D(z)\right) \\
&= xy + \frac{2z}{z^2 + 1}\,\cos(x) + 3y + D'(z).
\end{aligned}$$

Gleichsetzen mit $H_3$ liefert:

$$xy + \frac{2z}{z^2 + 1}\,\cos(x) + 3y + D'(z) = xy + 3y + \frac{2z\cos(x)}{z^2 + 1}.$$

Durch Vergleich der beiden Seiten ergibt sich:

$$D'(z) = 0 \quad \implies \quad D(z) = \text{const}.$$

Wir wählen die Integrationskonstante gleich null (da wir ein *ein* Potential suchen).

---

## Ergebnis

Ein Potential von $H$ ist somit:

$$\boxed{\ g(x, y, z) = xyz + \log(z^2 + 1)\,\cos(x) + 3yz\ }$$

## Verifikation

Wir bestätigen $\nabla g = H$ durch Nachrechnen aller partiellen Ableitungen:

$$\begin{aligned}
\frac{\partial g}{\partial x}
&= yz + \log(z^2 + 1)\cdot(-\sin(x)) \\
&= yz - \log(z^2 + 1)\,\sin(x) = H_1,
\\[1.5ex]
\frac{\partial g}{\partial y}
&= xz + 3z = H_2,
\\[1.5ex]
\frac{\partial g}{\partial z}
&= xy + \frac{2z}{z^2 + 1}\,\cos(x) + 3y = H_3.
\end{aligned}$$

Somit gilt tatsächlich $\nabla g = H$.

$\square$
