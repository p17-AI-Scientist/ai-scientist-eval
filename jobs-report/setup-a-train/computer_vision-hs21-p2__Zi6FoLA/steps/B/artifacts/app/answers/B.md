# Answer B

Two well-known non-linear activation functions are the **Rectified Linear Unit (ReLU)** and the **sigmoid (logistic) function**.

## 1. Rectified Linear Unit (ReLU)

**Definition:**

\[
\operatorname{ReLU}(x)=\max(0,x)=
\begin{cases}
0, & x\le 0,\\
x, & x>0.
\end{cases}
\]

**Why it is non-linear:**  
A linear/affine function has the form \(f(x)=ax+b\). If ReLU were affine, then from \(\operatorname{ReLU}(0)=0\) we would get \(b=0\), and from \(\operatorname{ReLU}(1)=1\) we would get \(a=1\). But then at \(x=-1\) the affine function would give \(-1\), whereas \(\operatorname{ReLU}(-1)=0\). Hence ReLU is not affine, so it is non-linear.

**Rough shape on \([-10,10]\):**  
For all \(x<0\), the output is exactly \(0\), so the graph lies on the horizontal axis. At \(x=0\), it is \(0\). For \(x>0\), the output equals \(x\), so the graph is a straight line of slope \(1\), rising from \(0\) to \(10\). Thus it is flat at zero on the left and linear on the right, with a kink at the origin.

```text
 y
10 |                /
   |               /
 5 |             /
   |           /
 0 |----------+---------------- x
  -10        0        10
```

## 2. Sigmoid (logistic) function

**Definition:**

\[
\sigma(x)=\frac{1}{1+e^{-x}}.
\]

**Why it is non-linear:**  
The sigmoid is not an affine function of \(x\). For example, its derivative is

\[
\sigma'(x)=\sigma(x)\bigl(1-\sigma(x)\bigr),
\]

which is not constant. Indeed, \(\sigma'(0)=\tfrac14\), while \(\sigma'(1)\approx 0.1966\), so the slope changes with \(x\). Therefore the sigmoid is non-linear.

**Rough shape on \([-10,10]\):**  
The sigmoid is an S-shaped curve. It is approximately \(0\) for very negative \(x\), passes through \(\sigma(0)=\tfrac12\), and approaches \(1\) for very positive \(x\). Over \([-10,10]\), it is nearly \(0\) on the left, rises smoothly around \(x=0\), and saturates near \(1\) on the right.

```text
 y
 1 |                  ______
   |               /
0.5|-----------/
   |        /
 0 |_____/
   -10    0     10
```

Some values:

\[
\begin{array}{c|ccccccc}
x & -10 & -5 & -2 & 0 & 2 & 5 & 10\\
\hline
\sigma(x) & 0.000045 & 0.0067 & 0.119 & 0.5 & 0.881 & 0.9933 & 0.99995
\end{array}
\]

Thus both ReLU and the sigmoid are non-linear activation functions; ReLU is piecewise linear with a kink at zero, while the sigmoid is a smooth S-shaped saturating function.
