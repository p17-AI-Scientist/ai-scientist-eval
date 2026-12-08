

The differential equation is
$$y'(x) + x^\alpha y(x) = 0, \quad x \in (0, \infty).$$
This is a first-order linear homogeneous ordinary differential equation with coefficient function $p(x) = -x^\alpha$, which is continuous on $(0, \infty)$.

**Step 1: Trivial solution**
By inspection, the zero function $y(x) \equiv 0$ satisfies the equation for every $\alpha \in \mathbb{R}$.

**Step 2: Non-trivial solutions**
Let $y: (0, \infty) \to \mathbb{R}$ be a solution that is not identically zero. Since $p(x)$ is continuous on the connected interval $(0, \infty)$, the uniqueness theorem for linear ODEs implies that $y(x)$ cannot have any zeros on $(0, \infty)$. Thus $y(x) \neq 0$ for all $x > 0$. We may therefore divide the differential equation by $y(x)$:
$$\frac{y'(x)}{y(x)} = -x^\alpha.$$
Noting that $\frac{d}{dx} \ln|y(x)| = \frac{y'(x)}{y(x)}$, we integrate both sides with respect to $x$:
$$\ln|y(x)| = -\int x^\alpha \, dx + C,$$
where $C \in \mathbb{R}$ is an integration constant. The antiderivative of $x^\alpha$ depends on whether $\alpha = -1$.

**Case 1: $\alpha \neq -1$**
We compute $\int x^\alpha \, dx = \frac{x^{\alpha+1}}{\alpha+1}$. Hence,
$$\ln|y(x)| = -\frac{x^{\alpha+1}}{\alpha+1} + C.$$
Exponentiating yields
$$|y(x)| = e^C \exp\left(-\frac{x^{\alpha+1}}{\alpha+1}\right).$$
Since $y(x)$ does not change sign on $(0, \infty)$, we can drop the absolute value by absorbing the sign into an arbitrary constant $K = \pm e^C$. Including the trivial solution $y \equiv 0$ (corresponding to $K=0$), the general solution is
$$y(x) = K \exp\left(-\frac{x^{\alpha+1}}{\alpha+1}\right), \quad K \in \mathbb{R}.$$

**Case 2: $\alpha = -1$**
Here $\int x^{-1} \, dx = \ln x$ (valid since $x > 0$). Thus,
$$\ln|y(x)| = -\ln x + C = \ln\left(\frac{1}{x}\right) + C.$$
Exponentiating gives
$$|y(x)| = e^C \cdot \frac{1}{x}.$$
Again, absorbing the sign into $K \in \mathbb{R}$ and including $K=0$, we obtain
$$y(x) = \frac{K}{x}, \quad K \in \mathbb{R}.$$

**Step 3: Verification**
- For $\alpha \neq -1$: $y'(x) = K \exp\left(-\frac{x^{\alpha+1}}{\alpha+1}\right) \cdot \left(-x^\alpha\right) = -x^\alpha y(x)$, so the ODE holds.
- For $\alpha = -1$: $y'(x) = -\frac{K}{x^2} = -\frac{1}{x} \cdot \frac{K}{x} = -x^{-1} y(x)$, so the ODE holds.

**Conclusion**
All real-valued solutions $y: (0, \infty) \to \mathbb{R}$ are given by:
$$
y(x) = 
\begin{cases}
K \exp\left(-\dfrac{x^{\alpha+1}}{\alpha+1}\right), & \text{if } \alpha \neq -1, \\[12pt]
\dfrac{K}{x}, & \text{if } \alpha = -1,
\end{cases}
$$
where $K \in \mathbb{R}$ is an arbitrary constant.