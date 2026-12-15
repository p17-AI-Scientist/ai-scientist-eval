# Earlier parts of this exam question

This question has earlier parts, already answered. The parts below were judged relevant to the part you are answering now. Each gives that part's question and the answer that was submitted for it. The problem setup they establish applies to your part too. Earlier parts not shown were judged irrelevant; do not assume they did not exist.

## Earlier part 1

You are taking a written university "Analysis" exam.

# Problem 5 (8 points)

## Problem context

Betrachten Sie die Differentialgleichung
$$y' + x^\alpha y = 0$$
Hier ist $\alpha$ ein reeller Parameter, und $y$ die gesuchte Funktion.

## Question A1 (2 points)

Finden Sie, in Abhängigkeit von $\alpha$, alle reellwertigen Lösungen $(0, \infty) \to \mathbb{R}$ der Differentialgleichung.

## How to submit

Write your complete answer to `/app/answers/A1.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 1

# Problem 5 (8 points)

## Problem context

Betrachten Sie die Differentialgleichung
$$y' + x^\alpha y = 0$$
Hier ist $\alpha$ ein reeller Parameter, und $y$ die gesuchte Funktion.

## Question A1 (2 points)

Finden Sie, in Abhängigkeit von $\alpha$, alle reellwertigen Lösungen $(0, \infty) \to \mathbb{R}$ der Differentialgleichung.

## Solution

Die allgemeine Lösung der Differentialgleichung $y' + x^\alpha y = 0$ hängt von dem Parameter $\alpha$ ab. Hier sind die Lösungen für verschiedene Werte von $\alpha$:

1. Für $\alpha = -2$:
   $$y(x) = C \cdot \exp\left(\frac{1}{x}\right)$$

2. Für $\alpha = -1$:
   $$y(x) = \frac{C}{x}$$

3. Für $\alpha = 0$:
   $$y(x) = C \cdot \exp(-x)$$

4. Für $\alpha = 1$:
   $$y(x) = C \cdot \exp\left(-\frac{x^2}{2}\right)$$

5. Für $\alpha = 2$:
   $$y(x) = C \cdot \exp\left(-\frac{x^3}{3}\right)$$

Allgemein ist die Lösung für $\alpha \neq -1$:
$$y(x) = C \cdot \exp\left(-\frac{x^{\alpha + 1}}{\alpha + 1}\right)$$

Für $\alpha = -1$ ist die Lösung:
$$y(x) = \frac{C}{x}$$
