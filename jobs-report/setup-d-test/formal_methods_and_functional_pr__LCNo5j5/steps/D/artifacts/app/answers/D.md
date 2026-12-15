# Solution: Count of Ass_NS Applications

## Derivation Tree Analysis

We derive $\langle S, \sigma_0 \rangle \to \sigma_{\text{final}}$ where:

$$S \equiv \texttt{while } y = 0 \texttt{ do } W \texttt{ end}$$

$$W \equiv \texttt{while } x > 0 \texttt{ do } (x := x - 2 \texttt{;} \ y := y + 3) \texttt{ end}.$$

The initial state is $\sigma_0 = \sigma_{\text{zero}}[x \mapsto 1]$, so $\sigma_0(x) = 1$ and $\sigma_0(y) = 0$.

The rule $\text{Ass}_{\text{NS}}$ is applied **only** when executing assignment statements, i.e., statements of the form $x := e$. Each such statement application contributes exactly one $\text{Ass}_{\text{NS}}$ rule instance to the derivation tree.

We now trace the execution and count every $\text{Ass}_{\text{NS}}$ application.

---

## Outer Loop — Iteration 1

Under $\sigma_0$, the condition $y = 0$ evaluates to $tt$ since $\sigma_0(y) = 0$. We apply $\text{WhT}_{\text{NS}}$ and must execute the body $W$.

---

## Inner Loop — Iteration 1

Under $\sigma_0$, the condition $x > 0$ evaluates to $tt$ since $\sigma_0(x) = 1 > 0$. We apply $\text{WhT}_{\text{NS}}$ and must execute the body $B = (x := x - 2 \texttt{;} \ y := y + 3)$.

By $\text{Seq}_{\text{NS}}$, we first execute $x := x - 2$, then $y := y + 3$.

### First Assignment — $\text{Ass}_{\text{NS}}$ (Count: 1)

$$\mathcal{A}[[x - 2]]\sigma_0 = \sigma_0(x) - 2 = 1 - 2 = -1.$$

$$\frac{}{\langle x := x - 2, \sigma_0 \rangle \to \sigma_0[x \mapsto -1]} \ (\text{Ass}_{\text{NS}})$$

Let $\sigma_{1a} = \sigma_0[x \mapsto -1]$, so $\sigma_{1a}(x) = -1$ and $\sigma_{1a}(y) = 0$.

### Second Assignment — $\text{Ass}_{\text{NS}}$ (Count: 2)

$$\mathcal{A}[[y + 3]]\sigma_{1a} = \sigma_{1a}(y) + 3 = 0 + 3 = 3.$$

$$\frac{}{\langle y := y + 3, \sigma_{1a} \rangle \to \sigma_{1a}[y \mapsto 3]} \ (\text{Ass}_{\text{NS}})$$

Let $\sigma_1 = \sigma_{1a}[y \mapsto 3]$, so $\sigma_1(x) = -1$ and $\sigma_1(y) = 3$.

By $\text{Seq}_{\text{NS}}$:

$$\frac{\langle x := x - 2, \sigma_0 \rangle \to \sigma_{1a} \quad \langle y := y + 3, \sigma_{1a} \rangle \to \sigma_1}{\langle x := x - 2 \texttt{;} \ y := y + 3, \sigma_0 \rangle \to \sigma_1} \ (\text{Seq}_{\text{NS}})$$

---

## Inner Loop — Termination

Under $\sigma_1$, the condition $x > 0$ evaluates to $ff$ since $\sigma_1(x) = -1$. We apply $\text{WhF}_{\text{NS}}$:

$$\frac{}{\langle \texttt{while } x > 0 \texttt{ do } B \texttt{ end}, \sigma_1 \rangle \to \sigma_1} \ (\text{WhF}_{\text{NS}})$$

The inner loop terminates. No more assignments are executed inside the inner loop.

---

## Outer Loop — Termination

Under $\sigma_1$, the condition $y = 0$ evaluates to $ff$ since $\sigma_1(y) = 3 \neq 0$. We apply $\text{WhF}_{\text{NS}}$:

$$\frac{}{\langle \texttt{while } y = 0 \texttt{ do } W \texttt{ end}, \sigma_1 \rangle \to \sigma_1} \ (\text{WhF}_{\text{NS}})$$

The outer loop terminates. No further statements (including assignments) are executed.

---

## Summary of $\text{Ass}_{\text{NS}}$ Applications

The program contains exactly two assignment statements, each executed exactly once:

1. **$\text{Ass}_{\text{NS}}$ (1st):** $\langle x := x - 2, \sigma_0 \rangle \to \sigma_{1a}$, where $\sigma_{1a} = \sigma_0[x \mapsto -1]$.

2. **$\text{Ass}_{\text{NS}}$ (2nd):** $\langle y := y + 3, \sigma_{1a} \rangle \to \sigma_1$, where $\sigma_1 = \sigma_{1a}[y \mapsto 3]$.

No other assignments exist in the program, and each of the two assignment statements is executed exactly once (the inner loop iterates only once before $x = -1 \ngtr 0$, and the outer loop iterates only once before $y = 3 \neq 0$).

## Answer

$\boxed{2}$
