

# Question B: Non-Linear Activation Functions

Below are two well-known non-linear activation functions, their mathematical definitions, and a description/plot of their shapes.

## 1. Rectified Linear Unit (ReLU)

**Mathematical Definition:**
The ReLU function is defined as the maximum of $0$ and the input $x$:
$$ \text{ReLU}(x) = \max(0, x) $$
This can also be written piecewise:
$$ \text{ReLU}(x) = \begin{cases} 0 & \text{if } x < 0 \\ x & \text{if } x \ge 0 \end{cases} $$

**Reasoning and Shape Description:**
The ReLU function is a piecewise linear function. 
*   **Reasoning for $x < 0$:** For any negative input, the maximum value between $0$ and the negative number is $0$. Thus, the function output is constant at $0$ for all negative inputs.
*   **Reasoning for $x \ge 0$:** For any non-negative input, the maximum value is the input itself ($x$). Thus, the function output grows linearly with a slope of $1$.

**Rough Plot (ASCII Art):**
The shape resembles a "kink" at the origin. It is a horizontal line at $y=0$ for $x \in [-10, 0]$ and a diagonal line with slope 1 for $x \in [0, 10]$.

```text
  y
  ^
  |         /
10|        /
  |       /
  |      /
  |     /
  |    /
  |   /
  |  /
  | /
  |/___________________> x
 -10  0
```

---

## 2. Sigmoid Function (Logistic Function)

**Mathematical Definition:**
The Sigmoid function is defined using the exponential function $e^x$:
$$ \sigma(x) = \frac{1}{1 + e^{-x}} $$

**Reasoning and Shape Description:**
The Sigmoid function produces a smooth, monotonic, S-shaped curve (sigmoid). 
*   **Reasoning for $x \to -\infty$:** As $x$ becomes large and negative, $-x$ becomes large and positive, making $e^{-x}$ very large. The denominator $(1 + e^{-x})$ becomes very large, causing the fraction to approach $0$.
*   **Reasoning for $x \to +\infty$:** As $x$ becomes large and positive, $e^{-x}$ approaches $0$. The denominator approaches $1$, causing the fraction to approach $1$.
*   **Reasoning for $x = 0$:** Substituting $x=0$, we get $\sigma(0) = \frac{1}{1 + e^{0}} = \frac{1}{1+1} = 0.5$.

Between $-10$ and $10$, the function transitions smoothly from a value very close to $0$ (at $x=-10$, $\approx 0.000045$) to a value very close to $1$ (at $x=10$, $\approx 0.99995$), with the steepest gradient occurring at the origin.

**Rough Plot (ASCII Art):**
The shape is an "S" curve bounded between $y=0$ and $y=1$.

```text
  y
  ^
1.0|          _______
   |        /
   |       /
   |      /
0.5|-----/-------------
   |    /
   |   /
   |  /
 0 | /
   |/___________________> x
  -10  0            10
```