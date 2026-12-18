# Question D — Count of $\text{Ass}_{\text{NS}}$ applications

## Solution

We count how many assignment statements are executed in the single pass of the derivation tree.

The rule is

$$\frac{}{\langle x \texttt{ := } e, \sigma \rangle \to \sigma[x \mapsto \mathcal{A}[\![e]\!]\sigma]} \;(\text{Ass}_{\text{NS}})$$

Each assignment statement $x \texttt{ := } e$ in the program, when evaluated, produces exactly one leaf in the derivation tree via this rule.

---

### Assignment statements in the program

The program is

$$\texttt{while } y = 0 \texttt{ do } \Bigl(\texttt{while } x > 0 \texttt{ do } (x := x - 2;\; y := y + 3)\texttt{ end}\Bigr)\texttt{ end}$$

The only assignments are the two inside the inner while body:

1. **$x := x - 2$**
2. **$y := y + 3$**

These two assignments are executed exactly once each — during the single iteration of the inner `while x > 0` loop (see Questions A–C). After that, both loops terminate and no assignments are executed again.

---

### Trace

Starting from $\sigma_0 = \{x \mapsto 1,\; y \mapsto 0\}$:

1. **Assignment 1:** $\langle x := x - 2,\; \sigma_0 \rangle \to \sigma_0'$ by $\text{Ass}_{\text{NS}}$.

   $\mathcal{A}[\![\,x - 2\,]\!]\sigma_0 = 1 - 2 = -1$, so $\sigma_0' = \{x \mapsto -1,\; y \mapsto 0\}$.

   **1st application of $\text{Ass}_{\text{NS}}$.**

2. **Assignment 2:** $\langle y := y + 3,\; \sigma_0' \rangle \to \sigma_a$ by $\text{Ass}_{\text{NS}}$.

   $\mathcal{A}[\![\,y + 3\,]\!]\sigma_0' = 0 + 3 = 3$, so $\sigma_a = \{x \mapsto -1,\; y \mapsto 3\}$.

   **2nd application of $\text{Ass}_{\text{NS}}$.**

No other assignments are encountered — the inner while terminates (guard $x > 0$ is false at $x = -1$) and then the outer while terminates (guard $y = 0$ is false at $y = 3$).

---

## Conclusion

Each of the two assignments in the program is executed exactly once, yielding exactly two leaves in the derivation tree under the $\text{Ass}_{\text{NS}}$ rule.

**Answer: 2**
