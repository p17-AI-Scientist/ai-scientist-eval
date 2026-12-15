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

Um zu zeigen, dass das Vektorfeld $F$ nicht konservativ ist, berechnen wir seinen Rotation. Ein Vektorfeld $F = (P, Q, R)$ ist genau dann konservativ, wenn sein Rotation null ist. Der Rotation von $F$ ist gegeben durch

$$\nabla \times F = \left( \frac{\partial R}{\partial y} - \frac{\partial Q}{\partial z}, \frac{\partial P}{\partial z} - \frac{\partial R}{\partial x}, \frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y} \right).$$

Gegeben ist das Vektorfeld

$$F(x, y, z) = \left( yz - \log(z^2 + 1)\sin(x), \quad xz, \quad xy + 3y + \frac{2z\cos(x)}{z^2 + 1} \right).$$

Identifizieren wir die Komponenten:

$$P = yz - \log(z^2 + 1)\sin(x), \quad Q = xz, \quad R = xy + 3y + \frac{2z\cos(x)}{z^2 + 1}.$$

Berechnen wir nun jede Komponente des Rotations:

1. Berechnung von $\frac{\partial R}{\partial y} - \frac{\partial Q}{\partial z}$:

$$\frac{\partial R}{\partial y} = \frac{\partial}{\partial y} \left( xy + 3y + \frac{2z\cos(x)}{z^2 + 1} \right) = x + 3,$$

$$\frac{\partial Q}{\partial z} = \frac{\partial}{\partial z} (xz) = x.$$

Somit,

$$\frac{\partial R}{\partial y} - \frac{\partial Q}{\partial z} = (x + 3) - x = 3.$$

2. Berechnung von $\frac{\partial P}{\partial z} - \frac{\partial R}{\partial x}$:

$$\frac{\partial P}{\partial z} = \frac{\partial}{\partial z} \left( yz - \log(z^2 + 1)\sin(x) \right) = y - \frac{2z\sin(x)}{z^2 + 1},$$

$$\frac{\partial R}{\partial x} = \frac{\partial}{\partial x} \left( xy + 3y + \frac{2z\cos(x)}{z^2 + 1} \right) = y - \frac{2z\sin(x)}{z^2 + 1}.$$

Somit,

$$\frac{\partial P}{\partial z} - \frac{\partial R}{\partial x} = \left( y - \frac{2z\sin(x)}{z^2 + 1} \right) - \left( y - \frac{2z\sin(x)}{z^2 + 1} \right) = 0.$$

3. Berechnung von $\frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y}$:

$$\frac{\partial Q}{\partial x} = \frac{\partial}{\partial x} (xz) = z,$$

$$\frac{\partial P}{\partial y} = \frac{\partial}{\partial y} \left( yz - \log(z^2 + 1)\sin(x) \right) = z.$$

Somit,

$$\frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y} = z - z = 0.$$

Zusammengefasst ist der Rotation von $F$:

$$\nabla \times F = (3, 0, 0).$$

Da der Rotation nicht der Nullvektor ist, ist $F$ nicht konservativ.

## Earlier part 2

## Question A2 (1 point)

Sei $G: \mathbb{R}^3 \to \mathbb{R}^3$ das Vektorfeld $G(x, y, z) = (0, z, 0)$. Finden Sie ein $\lambda \in \mathbb{R}$, sodass $H = F + \lambda G$ konservativ ist.

## How to submit

Write your complete answer to `/app/answers/A2.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 2

Um zu zeigen, dass $H = F + \lambda G$ konservativ ist, berechnen wir seinen Rotation. Ein Vektorfeld $H = (P_H, Q_H, R_H)$ ist genau dann konservativ, wenn sein Rotation null ist. Der Rotation von $H$ ist gegeben durch

$$\\nabla \\times H = \\left( \\frac{\\partial R_H}{\\partial y} - \\frac{\\partial Q_H}{\\partial z}, \\frac{\\partial P_H}{\\partial z} - \\frac{\\partial R_H}{\\partial x}, \\frac{\\partial Q_H}{\\partial x} - \\frac{\\partial P_H}{\\partial y} \\right).$$

Gegeben ist das Vektorfeld

$$H(x, y, z) = \\left( yz - \\log(z^2 + 1)\\sin(x), \\quad xz + \\lambda z, \\quad xy + 3y + \\frac{2z\\cos(x)}{z^2 + 1} \\right).$$

Identifizieren wir die Komponenten:

$$P_H = yz - \\log(z^2 + 1)\\sin(x), \\quad Q_H = xz + \\lambda z, \\quad R_H = xy + 3y + \\frac{2z\\cos(x)}{z^2 + 1}.$$

Berechnen wir nun jede Komponente des Rotations:

1. Berechnung von $\\frac{\\partial R_H}{\\partial y} - \\frac{\\partial Q_H}{\\partial z}$:

$$\\frac{\\partial R_H}{\\partial y} = \\frac{\\partial}{\\partial y} \\left( xy + 3y + \\frac{2z\\cos(x)}{z^2 + 1} \\right) = x + 3,$$

$$\\frac{\\partial Q_H}{\\partial z} = \\frac{\\partial}{\\partial z} (xz + \\lambda z) = x + \\lambda.$$

Somit,

$$\\frac{\\partial R_H}{\\partial y} - \\frac{\\partial Q_H}{\\partial z} = (x + 3) - (x + \\lambda) = 3 - \\lambda.$$

2. Berechnung von $\\frac{\\partial P_H}{\\partial z} - \\frac{\\partial R_H}{\\partial x}$:

$$\\frac{\\partial P_H}{\\partial z} = \\frac{\\partial}{\\partial z} \\left( yz - \\log(z^2 + 1)\\sin(x) \\right) = y - \\frac{2z\\sin(x)}{z^2 + 1},$$

$$\\frac{\\partial R_H}{\\partial x} = \\frac{\\partial}{\\partial x} \\left( xy + 3y + \\frac{2z\\cos(x)}{z^2 + 1} \\right) = y - \\frac{2z\\sin(x)}{z^2 + 1}.$$

Somit,

$$\\frac{\\partial P_H}{\\partial z} - \\frac{\\partial R_H}{\\partial x} = \\left( y - \\frac{2z\\sin(x)}{z^2 + 1} \\right) - \\left( y - \\frac{2z\\sin(x)}{z^2 + 1} \\right) = 0.$$

3. Berechnung von $\\frac{\\partial Q_H}{\\partial x} - \\frac{\\partial P_H}{\\partial y}$:

$$\\frac{\\partial Q_H}{\\partial x} = \\frac{\\partial}{\\partial x} (xz + \\lambda z) = z,$$

$$\\frac{\\partial P_H}{\\partial y} = \\frac{\\partial}{\\partial y} \\left( yz - \\log(z^2 + 1)\\sin(x) \\right) = z.$$

Somit,

$$\\frac{\\partial Q_H}{\\partial x} - \\frac{\\partial P_H}{\\partial y} = z - z = 0.$$

Zusammengefasst ist der Rotation von $H$:

$$\\nabla \\times H = (3 - \\lambda, 0, 0).$$

Da der Rotation null sein muss, damit $H$ konservativ ist, folgt:

$$3 - \\lambda = 0 \\implies \\lambda = 3.$$
