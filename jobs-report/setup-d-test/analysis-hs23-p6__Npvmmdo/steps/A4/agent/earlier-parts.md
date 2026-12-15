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

The third Taylor polynomial of $f(x, y) = e^{\sin(x) + y^2}$ at $(0, 0)$ is:

$$P_3(x, y) = 1 + x + \frac{1}{2} x^2 + y^2 + \frac{1}{6} x^3$$

## Earlier part 2

## Question A2 (1 point)

Bestimmen Sie die Jacobimatrix von $f$ für alle $(x, y) \in \mathbb{R}^2$.

## How to submit

Write your complete answer to `/app/answers/A2.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 2

The Jacobi matrix of the function $f(x, y) = e^{\sin(x) + y^2}$ for all $(x, y) \in \mathbb{R}^2$ is:

$$J_f(x, y) = \begin{pmatrix} e^{\sin(x) + y^2} \cos(x) & e^{\sin(x) + y^2} \cdot 2y\end{pmatrix}$$
