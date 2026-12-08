You are taking a written university "Numerical Methods for CS(E)" exam.

# Topic: Advantages of higher order quadrature rules (7 points)

## Problem context

It is known that for $f \in C^2(I), I = [0, 1]$, the quadrature error of the composite trapezoidal rule
$$E(n) = \int_0^1 f(x) \, dx - h \left( \frac{1}{2}f(0) + \sum_{i=1}^{n-1} f(ih) + \frac{1}{2}f(1) \right), \quad h = \frac{1}{n},$$
behaves like $E(n) = O(n^{-2})$, for $n \to \infty$. Thus, the trapezoidal rule could be used to solve any numerical quadrature problem with $C^2$-integrand up to arbitrary accuracy.

## Question 1 (7 points)

Explain why other higher-order composite quadrature rules are relevant, nevertheless.

## How to submit

Write your complete answer to `/app/answers/1.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.
