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

# Problem 6 – Question A1

**Function**
\[
    f(x, y) = e^{\sin x + y^{2}}\,.
\]

We need the third‑order Taylor polynomial of \(f\) at the point \((0,0)\).  The polynomial must contain all terms of total degree \(\le 3\).

---
## 1. Series that we will use

* The Taylor series of the sine function around \(0\):
  \[
      \sin x = x - \frac{x^{3}}{6} + O(x^{5}).
  \]
* The exponential series around \(0\):
  \[
      e^{u} = 1 + u + \frac{u^{2}}{2} + \frac{u^{3}}{6}+ O(u^{4}).
  \]
  (Here we keep terms up to total degree three in the variables \(x\) and \(y\).)

---
## 2. Write the inner expression \(u\)

Set
\[
    u = \sin x + y^{2}.
\]
Using the expansion of \(\sin x\):
\[
    u = \bigl(x - \frac{x^{3}}{6}\bigr) + y^{2} + O\bigl((x,y)^{4}\bigr).
\]
Thus, up to degree three,
\[
    u = x + y^{2} - \frac{x^{3}}{6}.
\]
The term \(-\frac{x^{3}}{6}\) is already of degree three, so we keep it for the later cancellation.

---
## 3. Expand the exponential

Insert the expression for \(u\) into the exponential series:
\[
    e^{u}=1+u+\frac{u^{2}}{2}+\frac{u^{3}}{6}+\dots
\]
We compute each piece, retaining only terms whose total degree is \(\le 3\).

### a) Linear term \(u\)
\[
    u = x + y^{2} - \frac{x^{3}}{6}.
\]
The linear part contributes \(x\); the \(y^{2}\) part is degree two; the \(-x^{3}/6\) part is degree three.

### b) Quadratic term \(\frac{u^{2}}{2}\)
First compute \(u^{2}\) up to degree three:
\[
    u^{2}= (x + y^{2})^{2} + O(4) \;=\; x^{2} + 2xy^{2} + O(4).
\]
Hence
\[
    \frac{u^{2}}{2}= \frac{x^{2}}{2} + xy^{2} + O(4).
\]
(The term \(y^{4}\) is degree four and is omitted.)

### c) Cubic term \(\frac{u^{3}}{6}\)
Only the cube of the linear part \(x\) contributes to degree three:
\[
    \frac{u^{3}}{6}= \frac{x^{3}}{6}+ O(4).
\]
Higher‑order mixed products such as \(x^{2}y^{2}\) have degree four or more and are discarded.

---
## 4. Collect terms up to degree three

Add the contributions:

* Constant term: \(1\).
* Degree‑1: \(x\).
* Degree‑2: \(\frac{x^{2}}{2} + y^{2}\).
* Degree‑3:
  \[\begin{aligned}
    &\text{from }u:\ -\frac{x^{3}}{6} \\
    &\text{from }\frac{u^{2}}{2}:\ + xy^{2} \\
    &\text{from }\frac{u^{3}}{6}:\ + \frac{x^{3}}{6}
  \end{aligned}\]
  The two \(x^{3}\) contributions cancel, leaving only \(xy^{2}\).

Therefore the third‑order Taylor polynomial is
\[
    T_{3}(x,y)= 1 + x + \frac{x^{2}}{2} + y^{2} + x y^{2}.
\]
All terms have total degree \(\le 3\) and the polynomial reproduces the function up to the required order.

---
## 5. Final answer

Write the polynomial exactly as required:

```
T_3(x,y) = 1 + x + \frac{1}{2}x^{2} + y^{2} + x y^{2}
```

This is the third Taylor polynomial of \(f(x,y)=e^{\sin x + y^{2}}\) at \((0,0)\).
