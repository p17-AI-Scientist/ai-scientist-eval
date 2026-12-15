# Earlier parts of this exam question

This question has earlier parts, already answered. The parts below were judged relevant to the part you are answering now. Each gives that part's question and the answer that was submitted for it. The problem setup they establish applies to your part too. Earlier parts not shown were judged irrelevant; do not assume they did not exist.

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

## Earlier part 3

## Question A3 (2 points)

Finden Sie die kritischen Punkte von $f$.

## How to submit

Write your complete answer to `/app/answers/A3.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 3

# Problem 3 – Question A3

**Function**

$$
 f:(-3,3)\times(-3,3)\to\mathbb{R},\qquad f(x,y)=\sin(x)\,\cos(y).
$$

**Critical points** are the points in the interior of the domain where the gradient vanishes, i.e.
$$\nabla f(x,y)=\bigl(\partial_x f,\partial_y f\bigr)=\bigl(0,0\bigr).$$

From part A2 we already have
$$\partial_x f(x,y)=\cos x\,\cos y,\qquad \partial_y f(x,y)=-\sin x\,\sin y.$$
Thus we must solve the system
$$\cos x\,\cos y=0,\qquad \sin x\,\sin y=0$$
for \((x,y)\in(-3,3)\times(-3,3)\).

---
### Solving the system
The two equations can be satisfied only if one factor of each product is zero, but the same variable cannot be zero in both equations because
* \(\cos t=0\) and \(\sin t=0\) never occur simultaneously for any real \(t\), and
* choosing the same factor (e.g. \(\cos x=0\) and \(\sin x=0\)) would make the other equation impossible.
Hence the only possibilities are
1. \(\cos x=0\) **and** \(\sin y=0\), or
2. \(\cos y=0\) **and** \(\sin x=0\).

#### Case 1: \(\cos x=0\) and \(\sin y=0\)
* \(\cos x=0\)  \(\Longrightarrow\)  \(x=\frac{\pi}{2}+k\pi\), \(k\in\mathbb{Z}\).
* \(\sin y=0\)  \(\Longrightarrow\)  \(y=m\pi\), \(m\in\mathbb{Z}\).

Within the open interval \((-3,3)\) we have
* \(x=\pm\frac{\pi}{2}\) (because \(\frac{3\pi}{2}\approx4.71>3\) and \(-\frac{3\pi}{2}\approx-4.71<-3\)),
* \(y=0\) (the only integer multiple of \(\pi\) inside the interval).
Thus we obtain the two points
$$\left(\frac{\pi}{2},\,0\right)\quad\text{and}\quad\left(-\frac{\pi}{2},\,0\right).$$

#### Case 2: \(\cos y=0\) and \(\sin x=0\)
* \(\cos y=0\)  \(\Longrightarrow\)  \(y=\frac{\pi}{2}+k\pi\), \(k\in\mathbb{Z}\).
* \(\sin x=0\)  \(\Longrightarrow\)  \(x=m\pi\), \(m\in\mathbb{Z}\).

Inside \((-3,3)\) we have
* \(y=\pm\frac{\pi}{2}\),
* \(x=0\).
Hence we obtain the two points
$$\left(0,\,\frac{\pi}{2}\right)\quad\text{and}\quad\left(0,\,-\frac{\pi}{2}\right).$$

---
### Result
Collecting all solutions, the critical points of \(f\) in its domain are
$$
\boxed{\\
\left(\frac{\pi}{2},\,0\right),\;\left(-\frac{\pi}{2},\,0\right),\;\left(0,\,\frac{\pi}{2}\right),\;\left(0,\,-\frac{\pi}{2}\right)\
}$$
each of which lies strictly inside \((-3,3)\times(-3,3)\).

These are the only points where the gradient vanishes, therefore they are the complete set of critical points of the given function.
