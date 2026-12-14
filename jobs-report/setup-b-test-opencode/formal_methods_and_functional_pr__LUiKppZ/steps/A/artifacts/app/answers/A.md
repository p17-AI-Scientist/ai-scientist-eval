# Answer to Question A

## Derivation Tree Analysis

### Initial Setup

The IMP statement $s$ is:
$$\texttt{while } y = 0 \texttt{ do } \; \texttt{while } x > 0 \texttt{ do } \; (x := x - 2 \texttt{ ; } y := y + 3) \texttt{ end} \texttt{ end}$$

Starting state: $\sigma_0 = \sigma_{\text{zero}}$ where $\sigma_0(x) = 1$ and $\sigma_0(y) = 0$ for all variables $y$.

---

### Step-by-Step Execution

We evaluate $\langle s, \sigma_0 \rangle \to \sigma_{\text{final}}$ using natural semantics.

#### Outer While Loop — First Check

Check the condition of the outer loop: $\mathcal{B}[[y = 0]]\sigma_0$. Since $\sigma_0(y) = 0$, the condition evaluates to $\text{tt}$. Therefore, we apply the **(WhT$_{\text{NS}}$)** rule:

$$\frac{
  \langle \;\texttt{while } x > 0 \texttt{ do } (x := x - 2 \texttt{ ; } y := y + 3) \texttt{ end}, \; \sigma_0 \;\rangle \to \sigma_1
  \qquad
  \langle \;\texttt{while } y = 0 \texttt{ do } (\cdots) \texttt{ end}, \; \sigma_1 \;\rangle \to \sigma_2
}{
  \langle \;\texttt{while } y = 0 \texttt{ do } (\cdots) \texttt{ end}, \; \sigma_0 \;\rangle \to \sigma_2
} \quad (\text{WhT}_{\text{NS}})
$$

Now we must evaluate the inner while loop in state $\sigma_0$ (still $x = 1$, $y = 0$).

#### Inner While Loop — First Iteration

Check the condition of the inner loop: $\mathcal{B}[[x > 0]]\sigma_0$. Since $\sigma_0(x) = 1 > 0$, the condition is $\text{tt}$. Apply **(WhT$_{\text{NS}}$)**:

$$\frac{
  \langle x := x - 2 \texttt{ ; } y := y + 3, \; \sigma_0 \;\rangle \to \sigma'
  \qquad
  \langle \;\texttt{while } x > 0 \texttt{ do } (x := x - 2 \texttt{ ; } y := y + 3) \texttt{ end}, \; \sigma' \;\rangle \to \sigma_1
}{
  \langle \;\texttt{while } x > 0 \texttt{ do } (\cdots) \texttt{ end}, \; \sigma_0 \;\rangle \to \sigma_1
} \quad (\text{WhT}_{\text{NS}})
$$

Now evaluate the body $x := x - 2 \texttt{ ; } y := y + 3$ in state $\sigma_0$ using **(Seq$_{\text{NS}}$)**:

$$\frac{
  \langle x := x - 2, \; \sigma_0 \;\rangle \to \sigma'
  \qquad
  \langle y := y + 3, \; \sigma' \;\rangle \to \sigma_{\text{body}}
}{
  \langle x := x - 2 \texttt{ ; } y := y + 3, \; \sigma_0 \;\rangle \to \sigma_{\text{body}}
} \quad (\text{Seq}_{\text{NS}})
$$

- **First assignment** (Ass$_{\text{NS}}$): $\mathcal{A}[[x - 2]]\sigma_0 = 1 - 2 = -1$, so $\sigma' = \sigma_0[x \mapsto -1]$, i.e. $\sigma'(x) = -1$, $\sigma'(y) = 0$.
- **Second assignment** (Ass$_{\text{NS}}$): $\mathcal{A}[[y + 3]]\sigma' = 0 + 3 = 3$, so $\sigma_{\text{body}} = \sigma'[y \mapsto 3]$, i.e. $\sigma_{\text{body}}(x) = -1$, $\sigma_{\text{body}}(y) = 3$.

Thus $\sigma' = (x \mapsto -1, y \mapsto 0)$ and $\sigma_{\text{body}} = (x \mapsto -1, y \mapsto 3)$.

#### Inner While Loop — Second Check (Termination)

Now evaluate $\langle \texttt{while } x > 0 \texttt{ do } (\cdots) \texttt{ end}, \; \sigma' \rangle$. Check: $\mathcal{B}[[x > 0]]\sigma'$. Since $\sigma'(x) = -1 \ngtr 0$, the condition is $\text{ff}$. Apply **(WhF$_{\text{NS}}$)**:

$$\frac{}{\langle \;\texttt{while } x > 0 \texttt{ do } (\cdots) \texttt{ end}, \; \sigma' \;\rangle \to \sigma'} \quad (\text{WhF}_{\text{NS}}) \quad \text{since } \mathcal{B}[[x > 0]]\sigma' = \text{ff}$$

This gives $\sigma_1 = \sigma' = (x \mapsto -1, y \mapsto 3)$.

**→ First application of (WhF$_{\text{NS}}$).**

#### Outer While Loop — Second Check (Termination)

Now evaluate $\langle \texttt{while } y = 0 \texttt{ do } (\cdots) \texttt{ end}, \; \sigma_1 \rangle$. Check: $\mathcal{B}[[y = 0]]\sigma_1$. Since $\sigma_1(y) = 3 \neq 0$, the condition is $\text{ff}$. Apply **(WhF$_{\text{NS}}$)**:

$$\frac{}{\langle \;\texttt{while } y = 0 \texttt{ do } (\cdots) \texttt{ end}, \; \sigma_1 \;\rangle \to \sigma_1} \quad (\text{WhF}_{\text{NS}}) \quad \text{since } \mathcal{B}[[y = 0]]\sigma_1 = \text{ff}$$

This gives $\sigma_2 = \sigma_1 = (x \mapsto -1, y \mapsto 3)$.

**→ Second application of (WhF$_{\text{NS}}$).**

---

### Derivation Tree (Summary)

The complete derivation tree is:

```
(WhF_NS)[2]
 └── while y=0 do ... evaluated at σ₁=(x↦-1, y↦3)
     └── (WhT_NS)[1]
         └── inner while evaluated at σ₀=(x↦1, y↦0)
             └── (WhT_NS)[1]
                 └── body: x:=x-2 ; y:=y+3 at σ₀ → σ_body=(x↦-1, y↦3)
                     └── (Ass_NS): x:=x-2 at σ₀ → σ'=(x↦-1, y↦0)
                     └── (Ass_NS): y:=y+3 at σ' → σ_body=(x↦-1, y↦3)
                 └── (WhF_NS)[1]: inner while at σ'=(x↦-1, y↦0)
                     x=-1 > 0 is false → terminates, result σ'=(x↦-1, y↦3)
         └── (WhF_NS)[2]: outer while at σ₁=(x↦-1, y↦3)
             y=3 = 0 is false → terminates, result σ₁=(x↦-1, y↦3)
```

---

### Answer

The rule **(WhF$_{\text{NS}}$)** is applied **2 times** in the derivation tree:

1. **Inner while loop**: $\mathcal{B}[[x > 0]]\sigma' = \mathcal{B}[[x > 0]](x \mapsto -1, y \mapsto 0) = \text{ff}$, so the inner loop terminates.
2. **Outer while loop**: $\mathcal{B}[[y = 0]]\sigma_1 = \mathcal{B}[[y = 0]](x \mapsto -1, y \mapsto 3) = \text{ff}$, so the outer loop terminates.

Each while loop iterates exactly once (the condition is true on the first check and false on the second), producing exactly one (WhF$_{\text{NS}}$) application per loop.

**Final answer: $\boxed{2}$**
