

### Activation Function 1: Sigmoid (Logistic)

**Mathematical Definition:**
$$\sigma(x) = \frac{1}{1 + e^{-x}}, \quad x \in \mathbb{R}$$

**Rigorous Analysis of Shape ($x \in [-10, 10]$):**
The sigmoid function is continuously differentiable ($C^\infty$) over $\mathbb{R}$. Its first derivative is $\sigma'(x) = \sigma(x)(1 - \sigma(x)) > 0$, proving it is strictly monotonically increasing. The second derivative $\sigma''(x) = \sigma(x)(1-\sigma(x))(1-2\sigma(x))$ changes sign at $\sigma(x)=0.5 \Rightarrow x=0$, identifying $(0, 0.5)$ as the unique inflection point where concavity switches from convex to concave. As $x \to -\infty$, $e^{-x} \to \infty \Rightarrow \sigma(x) \to 0$ (lower horizontal asymptote). As $x \to \infty$, $e^{-x} \to 0 \Rightarrow \sigma(x) \to 1$ (upper horizontal asymptote). On the interval $[-10, 10]$, the function is effectively bounded within $[0, 1]$, with values near $\pm 10$ already converged to the asymptotes.

**Rough Plot:**
```text
  y
1.0 |                       **********
    |                  ******
    |               ***
0.5 |----------*-------------------  (inflection at x=0)
    |         *
    |        *
    |      **
    |   ***
    | ******
0.0 |**************************
    +----+----+----+----+----+----+----+----+----+----+--> x
   -10   -8   -6   -4   -2    0    2    4    6    8   10
```

---

### Activation Function 2: Rectified Linear Unit (ReLU)

**Mathematical Definition:**
$$f(x) = \text{ReLU}(x) = \max(0, x) = \begin{cases} 0 & \text{if } x < 0 \\ x & \text{if } x \geq 0 \end{cases}$$

**Rigorous Analysis of Shape ($x \in [-10, 10]$):**
ReLU is continuous over $\mathbb{R}$ but non-differentiable at $x=0$. For $x < 0$, $f'(x) = 0$, resulting in a constant zero output. For $x > 0$, $f'(x) = 1$, resulting in linear growth with unit slope. At $x=0$, a left derivative of $0$ and a right derivative of $1$ meet, creating a "kink" where the function transitions from flat to linear. The range on $[-10, 10]$ is $[0, 10]$. This non-linearity is piecewise linear and introduces sparsity in activations for negative inputs.

**Rough Plot:**
```text
  y
10  |                           /
    |                         /
 5  |                      /
    |                   /
 0  |----------------*/------------------  (non-differentiable kink at x=0)
    |
    +----+----+----+----+----+----+----+----+----+----+--> x
   -10   -8   -6   -4   -2    0    2    4    6    8   10
```