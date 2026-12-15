# Earlier parts of this exam question

This question has earlier parts, already answered. The parts below were judged relevant to the part you are answering now. Each gives that part's question and the answer that was submitted for it. The problem setup they establish applies to your part too. Earlier parts not shown were judged irrelevant; do not assume they did not exist.

## Earlier part 2

## Question A2 (1 point)

Bestimmen Sie die Jacobimatrix von $f$ für alle $(x, y) \in \mathbb{R}^2$.

## How to submit

Write your complete answer to `/app/answers/A2.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 2

# Problem 6 – Question A2

**Function**

\[
    f(x, y) = e^{\sin x + y^{2}}\,.
\]

The Jacobian matrix of a function \(f : \mathbb{R}^{2} \to \mathbb{R}\) consists of the first‑order partial derivatives.  Since the codomain is one‑dimensional, the Jacobian is a \(1 \times 2\) row vector (the gradient of \(f\)).

## Partial derivatives

1. **Derivative with respect to \(x\)**
   \[
   \frac{\partial f}{\partial x}(x,y)
   = e^{\sin x + y^{2}} \cdot \frac{d}{dx}\bigl(\sin x + y^{2}\bigr)
   = e^{\sin x + y^{2}} \cdot \cos x.
   \]
   The term \(y^{2}\) is constant w.r.t. \(x\), so its derivative is zero.

2. **Derivative with respect to \(y\)**
   \[
   \frac{\partial f}{\partial y}(x,y)
   = e^{\sin x + y^{2}} \cdot \frac{d}{dy}\bigl(\sin x + y^{2}\bigr)
   = e^{\sin x + y^{2}} \cdot 2y.
   \]
   Here \(\sin x\) is constant w.r.t. \(y\).

## Jacobian matrix

Collecting the two partial derivatives we obtain the Jacobian (gradient) of \(f\):

\[
J_f(x,y) = \begin{bmatrix}
    \frac{\partial f}{\partial x}(x,y) & \frac{\partial f}{\partial y}(x,y)
\end{bmatrix}
= \begin{bmatrix}
    e^{\sin x + y^{2}}\,\cos x & 2y\,e^{\sin x + y^{2}}
\end{bmatrix}.
\]

Thus, for *every* \((x,y) \in \mathbb{R}^{2}\), the Jacobian matrix of \(f\) is the row vector above.

---

*The derivation uses only the chain rule and the elementary derivatives \(\frac{d}{dx}\sin x = \cos x\) and \(\frac{d}{dy} y^{2}=2y\). No further assumptions are required.*
