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
