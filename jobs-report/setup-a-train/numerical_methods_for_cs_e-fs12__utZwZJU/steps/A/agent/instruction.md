You are taking a written university "Numerical Methods for CS(E)" exam.

# Topic: Zero finding (30 points)

## Problem context

Let $\mathbf{A} \in \mathbb{R}^{n,n}$ be a large sparse s.p.d. matrix and $\mathbf{b} \in \mathbb{R}^n$. Problem 3 considers the non-linear system of equations
$$\text{seek } \mathbf{x} \in \mathbb{R}^n : \quad \left( \mathbf{A} + \|\mathbf{x}\|_2^2 \mathbf{I} \right) \mathbf{x} = \mathbf{b} \quad (1)$$
The non-linear system of equations (1) may be recast as a non-linear system with $n+1$ unknowns
$$\text{seek } \mathbf{x} \in \mathbb{R}^n, \lambda \in \mathbb{R} : \quad \begin{cases} (\mathbf{A} + \lambda \mathbf{I})\mathbf{x} = \mathbf{b}, \\ \|\mathbf{x}\|_2^2 - \lambda = 0. \end{cases} \quad (2)$$

## Question A (10 points)

Formulate the Newton iteration for (2).

## How to submit

Write your complete answer to `/app/answers/A.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.
