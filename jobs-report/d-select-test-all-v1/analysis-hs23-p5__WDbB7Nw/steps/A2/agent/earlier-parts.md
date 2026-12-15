# Earlier parts of this exam question

This question has earlier parts, already answered. The parts below were judged relevant to the part you are answering now. Each gives that part's question and the answer that was submitted for it. The problem setup they establish applies to your part too. Earlier parts not shown were judged irrelevant; do not assume they did not exist.

## Earlier part 1

You are taking a written university "Analysis" exam.

# Problem 5 (8 points)

## Problem context

Betrachten Sie die Differentialgleichung
$$y' + x^\alpha y = 0$$
Hier ist $\alpha$ ein reeller Parameter, und $y$ die gesuchte Funktion.

## Question A1 (2 points)

Finden Sie, in Abhängigkeit von $\alpha$, alle reellwertigen Lösungen $(0, \infty) \to \mathbb{R}$ der Differentialgleichung.

## How to submit

Write your complete answer to `/app/answers/A1.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 1

# Problem 5 – Question A1

**Differential equation**

$$
 y' + x^{\alpha}\, y = 0, \qquad x\in (0,\infty),\; \alpha\in\mathbb{R}.
$$

We look for all real‑valued functions \(y:(0,\infty)\to\mathbb{R}\) that satisfy the equation.

---

## 1. Solving the linear ODE
The equation is first‑order linear with integrating factor

$$\mu(x)=\exp\!\left(\int x^{\alpha}\,dx\right).
$$

### Case \(\alpha \neq -1\)


\[
\int x^{\alpha}\,dx = \frac{x^{\alpha+1}}{\alpha+1}+C_{0}.
\]

Choosing the integrating factor without the arbitrary constant gives

\[
\mu(x)=\exp\!\left(\frac{x^{\alpha+1}}{\alpha+1}\right).
\]

Multiplying the ODE by \(\mu(x)\) yields

\[
\frac{d}{dx}\bigl( y\,\mu(x)\bigr)=0 \quad\Longrightarrow\quad y\,\mu(x)=C,
\]

where \(C\) is an arbitrary real constant. Solving for \(y\) gives

\[
 y(x)=C\,\exp\!\Bigl(-\frac{x^{\alpha+1}}{\alpha+1}\Bigr),\qquad x>0.
\]

Because \(x>0\), the power \(x^{\alpha+1}=\exp\bigl((\alpha+1)\ln x\bigr)\) is well defined for every real \(\alpha\). Hence the formula is valid for all \(\alpha\neq -1\).

### Case \(\alpha = -1\)

The ODE becomes

\[
 y' + \frac{1}{x}\,y = 0.
\]

Separating variables:

\[
 \frac{y'}{y}= -\frac{1}{x} \quad\Longrightarrow\quad \int\frac{y'}{y}\,dx = -\int\frac{1}{x}\,dx,
\]

which gives

\[
 \ln|y| = -\ln x + C \quad\Longrightarrow\quad |y| = C_1\,x^{-1}.
\]

Absorbing the sign into the constant yields the family

\[
 y(x)=C\,x^{-1},\qquad x>0,
\]

with an arbitrary real constant \(C\).

---

## 2. Summary of all real solutions on \((0,\infty)\)

- **If \(\alpha \neq -1\):**
  
  $$\boxed{\; y(x)=C\,\exp\!\Bigl(-\frac{x^{\alpha+1}}{\alpha+1}\Bigr),\qquad C\in\mathbb{R}.\; }$$

- **If \(\alpha = -1\):**
  
  $$\boxed{\; y(x)=C\,x^{-1},\qquad C\in\mathbb{R}.\; }$$

These formulas provide *all* real‑valued solutions on the interval \((0,\infty)\) for any real parameter \(\alpha\).

---

**Remark.** The solution for \(\alpha=-1\) can be obtained as the limit of the general formula when \(\alpha\to-1\), because

$$\lim_{\alpha\to-1}\exp\!\Bigl(-\frac{x^{\alpha+1}}{\alpha+1}\Bigr)=x^{-1},$$

so the two cases fit together continuously.
