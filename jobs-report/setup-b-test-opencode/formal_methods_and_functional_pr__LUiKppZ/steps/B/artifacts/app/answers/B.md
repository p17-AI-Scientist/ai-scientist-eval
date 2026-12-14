# Answer to Question B

## Derivation Tree Analysis

### Recall the Statement and Initial State

The IMP statement $s$ is:
$$\texttt{while } y = 0 \texttt{ do } \; \texttt{while } x > 0 \texttt{ do } \; (x := x - 2 \texttt{ ; } y := y + 3) \texttt{ end} \texttt{ end}$$

Starting state: $\sigma_0 = \sigma_{\text{zero}}$, where $\sigma_0(x) = 1$ and $\sigma_0(y) = 0$ for all variables $y$.

---

### Execution Trace

#### Outer Loop — First Check (Condition True)

Evaluate $\langle s, \sigma_0 \rangle$. The outer condition is $\mathcal{B}[[y = 0]]\sigma_0 = \text{tt}$ since $\sigma_0(y) = 0$. Apply **(WhT$_{\text{NS}}$)**:

$$\frac{
  \langle \;\texttt{inner while}, \; \sigma_0 \;\rangle \to \sigma_1
  \qquad
  \langle \;\texttt{outer while}, \; \sigma_1 \;\rangle \to \sigma_{\text{final}}
}{
  \langle s, \; \sigma_0 \;\rangle \to \sigma_{\text{final}}
} \quad (\text{WhT}_{\text{NS}}) \quad [\mathcal{B}[[y = 0]]\sigma_0 = \text{tt}]$$

**→ 1st application of (WhT$_{\text{NS}}$)** (outer loop).

#### Inner Loop — First Check (Condition True)

Now evaluate the inner loop in state $\sigma_0$ (still $x = 1, y = 0$). The inner condition is $\mathcal{B}[[x > 0]]\sigma_0 = \text{tt}$ since $1 > 0$. Apply **(WhT$_{\text{NS}}$)**:

$$\frac{
  \langle x := x - 2 \texttt{ ; } y := y + 3, \; \sigma_0 \;\rangle \to \sigma_{\text{body}}
  \qquad
  \langle \;\texttt{inner while}, \; \sigma' \;\rangle \to \sigma_1
}{
  \langle \;\texttt{inner while}, \; \sigma_0 \;\rangle \to \sigma_1
} \quad (\text{WhT}_{\text{NS}}) \quad [\mathcal{B}[[x > 0]]\sigma_0 = \text{tt}]$$

This gives $\sigma_1 = \sigma' = (x \mapsto -1, y \mapsto 3)$.

**→ 2nd application of (WhT$_{\text{NS}}$)** (inner loop).

#### Inner Loop — Second Check (Condition False)

Evaluate $\langle \texttt{inner while}, \sigma' \rangle$. Condition: $\mathcal{B}[[x > 0]]\sigma' = \mathcal{B}[[x > 0]](x \mapsto -1, y \mapsto 0) = \text{ff}$. Apply **(WhF$_{\text{NS}}$)**.

#### Outer Loop — Second Check (Condition False)

Evaluate $\langle \texttt{outer while}, \sigma_1 \rangle$. Condition: $\mathcal{B}[[y = 0]]\sigma_1 = \mathcal{B}[[y = 0]](x \mapsto -1, y \mapsto 3) = \text{ff}$. Apply **(WhF$_{\text{NS}}$)**.

---

### Derivation Tree (Focused on WhT$_{\text{NS}}$)

```
(WhT_NS)[1]  ← outer loop: y=0 is true at σ₀
 └── (WhT_NS)[2]  ← inner loop: x>0 is true at σ₀
     └── body executes: x := x - 2 ; y := y + 3
     └── (WhF_NS): inner loop terminates at σ'=(x↦-1, y↦0)
 └── (WhF_NS): outer loop terminates at σ₁=(x↦-1, y↦3)
```

---

### Answer

The rule **(WhT$_{\text{NS}}$)** is applied **2 times**:

1. **Outer loop**: $\mathcal{B}[[y = 0]]\sigma_0 = \text{tt}$, so the outer loop takes the "then" branch once.
2. **Inner loop**: $\mathcal{B}[[x > 0]]\sigma_0 = \text{tt}$, so the inner loop takes the "then" branch once.

Each while loop executes exactly one iteration (condition true once), then terminates (condition false once). Hence each while loop contributes exactly one (WhT$_{\text{NS}}$) application.

**Final answer: $\boxed{2}$**
