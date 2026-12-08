

### Question B: Non-Linear Activation Functions

#### 1. Rectified Linear Unit (ReLU)
**Mathematical Definition:**
$$ f(x) = \max(0, x) $$
Equivalently expressed as a piecewise function:
$$
f(x) = \begin{cases} 
0 & \text{if } x < 0 \\
x & \text{if } x \ge 0 
\end{cases}
$$
*Reasoning for non-linearity:* The function has a discontinuous derivative at $x=0$ (subgradient exists but is not unique), and it does not satisfy the superposition principle $f(ax + by) \neq af(x) + bf(y)$ in general.

**Shape between $-10$ and $10$:**
The ReLU function is linear for positive inputs and zero for negative inputs, creating a "hinge" shape. It is constant at $y=0$ for $x \in [-10, 0]$ and increases linearly with a slope of $1$ for $x \in [0, 10]$.

```text
  y
 10 |
    |      /
    |     /
    |    /
    |   /
    |  /
    | /
  0 |/_____________________
    |-10          10      x
```

---

#### 2. Sigmoid Function
**Mathematical Definition:**
$$ f(x) = \frac{1}{1 + e^{-x}} $$
*Reasoning for non-linearity:* The derivative is $f'(x) = f(x)(1 - f(x))$, which varies with $x$. Since the rate of change is not constant, the function is strictly non-linear.

**Shape between $-10$ and $10$:**
The sigmoid function is a smooth, monotonically increasing, S-shaped curve bounded between $0$ and $1$. 
- As $x \to -\infty$, $f(x) \to 0$ (asymptotically).
- At $x = 0$, $f(0) = 0.5$ (inflection point).
- As $x \to +\infty$, $f(x) \to 1$ (asymptotically).
In the interval $[-10, 10]$, the function transitions from nearly $0$ (at $x=-10$, $f(-10) \approx 4.5 \times 10^{-5}$) to nearly $1$ (at $x=10$, $f(10) \approx 1 - 4.5 \times 10^{-5}$), with the steepest slope occurring at the origin.

```text
  y
1.0 |               __________
    |             /
    |           /
0.5 |          /
    |         /
    |       /
    |     /
    |   /
0.0 |__/_____________________
    |-10          10      x
```