Two well-known non-linear activation functions are the **Rectified Linear Unit (ReLU)** and the **sigmoid** function.

## 1. ReLU (Rectified Linear Unit)

The ReLU activation is defined for \(x \in \mathbb{R}\) by
\[
\operatorname{ReLU}(x) = \max(0,x)
=
\begin{cases}
0, & x < 0,\\
x, & x \ge 0.
\end{cases}
\]

It is non-linear because it is piecewise linear with a kink at \(x=0\); it does not satisfy linearity, since for example
\[
\operatorname{ReLU}(-1+2)=\operatorname{ReLU}(1)=1,
\]
but
\[
\operatorname{ReLU}(-1)+\operatorname{ReLU}(2)=0+2=2.
\]

### Rough shape on \([-10,10]\)

For \(x \in [-10,0]\), the value is constantly \(0\). At \(x=0\) it is \(0\). For \(x \in [0,10]\), the value increases linearly with slope \(1\), reaching \(10\) at \(x=10\).

A rough ASCII plot is:
```
y
10 |                         /
   |                       /
   |                     /
   |                   /
   |                 /
 5 |               /
   |             /
   |           /
   |         /
   |       /
 0 |-------/------------------ x
  -10      0        10
```

## 2. Sigmoid function

The sigmoid activation is defined by
\[
\sigma(x) = \frac{1}{1+e^{-x}}.
\]

It is non-linear because it is not an affine function of \(x\). Its derivative is
\[
\sigma'(x)=\sigma(x)\bigl(1-\sigma(x)\bigr)>0,
\]
so it is strictly increasing, but its slope is not constant. Moreover,
\[
\lim_{x\to -\infty}\sigma(x)=0,
\qquad
\sigma(0)=\frac12,
\qquad
\lim_{x\to +\infty}\sigma(x)=1.
\]

Thus its graph is an S-shaped curve that is close to \(0\) for very negative \(x\), passes through \((0,0.5)\), and approaches \(1\) for very positive \(x\).

### Rough shape on \([-10,10]\)

For large negative values, e.g. \(x=-10\), the sigmoid is very close to \(0\). Around \(x=0\), it rises steeply through \(0.5\). For large positive values, e.g. \(x=10\), it is very close to \(1\).

A rough ASCII plot is:
```
y
1 |                         ______
  |                     __/
  |                  _/
0.5|---------------/----------- x
  |             _/
  |         ___/
0 |________/
  -10      0        10
```

**Summary:**
\[
\operatorname{ReLU}(x)=\max(0,x),
\qquad
\sigma(x)=\frac{1}{1+e^{-x}}.
\]
ReLU is zero for negative inputs and linear with slope \(1\) for positive inputs. The sigmoid is a smooth S-shaped curve bounded between \(0\) and \(1\), with value \(1/2\) at \(x=0\).
