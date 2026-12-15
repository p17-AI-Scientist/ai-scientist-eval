# Earlier parts of this exam question

This question has earlier parts, already answered. The parts below were judged relevant to the part you are answering now. Each gives that part's question and the answer that was submitted for it. The problem setup they establish applies to your part too. Earlier parts not shown were judged irrelevant; do not assume they did not exist.

## Earlier part 1

You are taking a written university "Analysis" exam.

# Problem 3 (8 points)

## Problem context

Sei $f: (-3, 3) \times (-3, 3) \to \mathbb{R}$ die Funktion $f(x, y) = \sin(x) \cos(y)$.

## Question A1 (1 point)

Begründen Sie, warum $f$ eine $C^\infty$-Funktion ist.

## How to submit

Write your complete answer to `/app/answers/A1.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 1

# Problem 3 – Question A1

**Claim:** The function

$$f\colon (-3,3)\times(-3,3) \to \mathbb{R},\qquad f(x,y)=\sin(x)\,\cos(y)$$

is a $C^{\infty}$‑function, i.e. it possesses continuous partial derivatives of every order on its domain.

**Reasoning**

1. **Smoothness of elementary functions.**
   The one‑variable functions $\sin:\mathbb{R}\to\mathbb{R}$ and $\cos:\mathbb{R}\to\mathbb{R}$ are classic elementary transcendental functions.  Both are infinitely differentiable on the whole real line, and all their derivatives are again elementary trigonometric functions:
   \[
   \frac{d^k}{dx^k}\sin(x)=\sin\bigl(x+\tfrac{k\pi}{2}\bigr),\qquad
   \frac{d^k}{dx^k}\cos(x)=\cos\bigl(x+\tfrac{k\pi}{2}\bigr)
   \]
   In particular each derivative exists and is continuous for every $x\in\mathbb{R}$.

2. **Smoothness of projection maps.**
   The maps
   \[p_1(x,y)=x,\qquad p_2(x,y)=y\]
   are linear (hence $C^{\infty}$) from $\mathbb{R}^2$ to $\mathbb{R}$.  Their restrictions to the open rectangle $(-3,3)\times(-3,3)$ remain $C^{\infty}$ because smoothness is a local property.

3. **Composition preserves smoothness.**
   Given a $C^{\infty}$ function $g:\mathbb{R}\to\mathbb{R}$ and a $C^{\infty}$ map $p:\mathbb{R}^2\to\mathbb{R}$, the composition $g\circ p$ is $C^{\infty}$ on the domain of $p$.  Applying this twice we obtain the two one‑variable smooth functions
   \[\sin\circ p_1\;(x,y)=\sin(x),\qquad \cos\circ p_2\;(x,y)=\cos(y).
   \]
   Both are $C^{\infty}$ on $(-3,3)\times(-3,3)$.

4. **Product of smooth functions is smooth.**
   If $u$ and $v$ are $C^{\infty}$ on an open set $U\subset\mathbb{R}^n$, then the pointwise product $uv$ is also $C^{\infty}$ on $U$.  This follows from the Leibniz rule for higher order derivatives, which expresses any mixed partial derivative of $uv$ as a finite sum of products of derivatives of $u$ and $v$, each of which is continuous.

5. **Application to $f$.**
   The function $f$ is exactly the product of the two smooth functions obtained in step 3:
   \[f(x,y)= (\sin\circ p_1)(x,y)\;\cdot\;(\cos\circ p_2)(x,y).
   \]
   Hence, by step 4, $f$ is $C^{\infty}$ on the whole rectangle $(-3,3)\times(-3,3)$.

6. **Restriction does not affect smoothness.**
   Since $\sin$ and $\cos$ are smooth on all of $\mathbb{R}$, the restriction of their product to the open set $(-3,3)\times(-3,3)$ does not introduce any singularities; all partial derivatives of any order exist and remain continuous when approached from within the domain.

---

**Conclusion:** $f(x,y)=\sin(x)\cos(y)$ is a $C^{\infty}$ function on $(-3,3)\times(-3,3)$ because it is the product of two infinitely differentiable (smooth) one‑variable functions after embedding them via smooth projections, and the product of smooth functions is smooth.

## Earlier part 2

## Question A2 (2 points)

Berechnen Sie für alle $(x, y)$ im Definitionsbereich von $f$ den Gradienten und die Hessische von $f$.

## How to submit

Write your complete answer to `/app/answers/A2.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 2

# Problem 3 – Question A2

**Function**

$$
f: (-3,3)\times(-3,3)\to\mathbb{R},\qquad f(x,y)=\sin(x)\cos(y).
$$

### Gradient

The gradient consists of the first‑order partial derivatives.

$$
\frac{\partial f}{\partial x}(x,y)=\cos x\cos y,\qquad
\frac{\partial f}{\partial y}(x,y)=-\sin x\sin y.
$$

Hence

$$
\boxed{\nabla f(x,y)=\bigl(\cos x\cos y,\; -\sin x\sin y\bigr)}.
$$

### Hessian

The Hessian matrix $H_f$ is

$$
H_f(x,y)=\begin{pmatrix}
\frac{\partial^2 f}{\partial x^2} & \frac{\partial^2 f}{\partial x\partial y}\\[4pt]
\frac{\partial^2 f}{\partial y\partial x} & \frac{\partial^2 f}{\partial y^2}
\end{pmatrix}
=
\begin{pmatrix}
-\sin x\cos y & -\cos x\sin y\\[4pt]
-\cos x\sin y & -\sin x\cos y
\end{pmatrix}.
$$

**Derivations**

* $\displaystyle \frac{\partial^2 f}{\partial x^2}= \frac{\partial}{\partial x}(\cos x\cos y)= -\sin x\cos y.$
* $\displaystyle \frac{\partial^2 f}{\partial y^2}= \frac{\partial}{\partial y}(-\sin x\sin y)= -\sin x\cos y.$
* $\displaystyle \frac{\partial^2 f}{\partial x\partial y}= \frac{\partial}{\partial y}(\cos x\cos y)= -\cos x\sin y,$
  and by Clairaut’s theorem the mixed derivative $\partial^2 f/(\partial y\partial x)$ equals the same value.

All expressions are valid for every $(x,y)\in(-3,3)\times(-3,3)$ because $f$ is $C^\infty$ on this open set (see part A1).
