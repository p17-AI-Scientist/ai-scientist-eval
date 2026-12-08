# Question B

Two well-known non-linear activation functions are the **Rectified Linear Unit (ReLU)** and the **sigmoid function**.

## 1. Rectified Linear Unit (ReLU)

### Definition

For an input \(x \in \mathbb{R}\), the ReLU activation is defined as

\[
\mathrm{ReLU}(x) = \max(0,x)
=
\begin{cases}
0, & x < 0,\\
x, & x \ge 0.
\end{cases}
\]

### Shape between \(-10\) and \(10\)

For \(x \in [-10,0]\), the function is constantly \(0\). At \(x=0\) there is a kink, and for \(x \in (0,10]\) the function equals \(x\), so it rises linearly from \(0\) to \(10\).

Rough ASCII plot:

```text
 y
10 |                         /
   |                       /
   |                     /
   |                   /
   |                 /
   |               /
   |             /
   |           /
   |         /
 0 |_________/________________ x
  -10       0        10
```

The ReLU is non-linear because it is not an affine function of \(x\): it is zero on the whole negative half-line and equal to \(x\) on the positive half-line, with a kink at \(x=0\).

## 2. Sigmoid function

### Definition

For an input \(x \in \mathbb{R}\), the sigmoid activation is defined as

\[
\sigma(x) = \frac{1}{1+e^{-x}}.
\]

### Shape between \(-10\) and \(10\)

The sigmoid is a smooth, monotone increasing S-shaped curve. It is close to \(0\) for very negative \(x\), equals \(0.5\) at \(x=0\), and is close to \(1\) for very positive \(x\). For example,

\[
\sigma(-10) \approx 0.000045,\qquad
\sigma(0)=0.5,\qquad
\sigma(10)\approx 0.999955.
\]

Rough ASCII plot:

```text
 y
 1 |                         ______
   |                     ___/
   |                  __/
0.5|---------------__/-------------
   |             __/
   |          __/
   |       __/
 0 |_____/________________________ x
  -10       0        10
```

The sigmoid is non-linear because it is not an affine function of \(x\); its graph is a bounded S-shaped curve with range \((0,1)\).
