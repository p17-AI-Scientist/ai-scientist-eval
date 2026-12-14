# Solution to Question B

## Answer: 2

The rule $\text{WhT}_{\text{NS}}$ is applied **2 times** in the derivation tree.

---

## Derivation

Recall the statement and initial state from Question A:

$$s = \texttt{while } y = 0 \texttt{ do } \big(\texttt{while } x > 0 \texttt{ do } (x := x - 2; \ y := y + 3)\texttt{ end}\big) \texttt{ end}$$

Starting from $\sigma_0$ where $\sigma_0(x) = 1$ and $\sigma_0(y) = 0$.

### Evaluation of each while-loop condition

The derivation proceeds as follows:

**Step 1 — Outer while, state $\sigma_0 = \{x \mapsto 1, y \mapsto 0\}$:**

Condition: $\mathcal{B}[[y = 0]]\sigma_0$. Since $\sigma_0(y) = 0$, this evaluates to **true** (tt).

Because the condition is true, the outer while-loop rule applies:

> **$\text{WhT}_{\text{NS}}$ application #1:**
> $$\frac{\langle \texttt{inner while}, \sigma_0 \rangle \to \sigma_2 \qquad \langle \texttt{outer while}, \sigma_2 \rangle \to \sigma_2}{\langle \texttt{outer while}, \sigma_0 \rangle \to \sigma_2}$$

---

**Step 2 — Inner while, state $\sigma_0 = \{x \mapsto 1, y \mapsto 0\}$:**

Condition: $\mathcal{B}[[x > 0]]\sigma_0$. Since $\sigma_0(x) = 1 > 0$, this evaluates to **true** (tt).

Because the condition is true, the inner while-loop rule applies:

> **$\text{WhT}_{\text{NS}}$ application #2:**
> $$\frac{\langle x := x - 2; \ y := y + 3, \sigma_0 \rangle \to \sigma_2 \qquad \langle \texttt{inner while}, \sigma_2 \rangle \to \sigma_2}{\langle \texttt{inner while}, \sigma_0 \rangle \to \sigma_2}$$

---

**Step 3 — Body execution:**

Execute $x := x - 2; \ y := y + 3$ at state $\sigma_0$:
- $\langle x := x - 2, \sigma_0 \rangle \to \sigma_1 = \{x \mapsto -1, y \mapsto 0\}$ (by $\text{Ass}_{\text{NS}}$)
- $\langle y := y + 3, \sigma_1 \rangle \to \sigma_2 = \{x \mapsto -1, y \mapsto 3\}$ (by $\text{Ass}_{\text{NS}}$)
- $\langle x := x - 2; \ y := y + 3, \sigma_0 \rangle \to \sigma_2$ (by $\text{Seq}_{\text{NS}}$)

---

**Step 4 — Inner while, state $\sigma_2 = \{x \mapsto -1, y \mapsto 3\}$:**

Condition: $\mathcal{B}[[x > 0]]\sigma_2$. Since $\sigma_2(x) = -1 \not> 0$, this evaluates to **false** (ff).

Apply $\text{WhF}_{\text{NS}}$ (not $\text{WhT}_{\text{NS}}$): $\langle \texttt{inner while}, \sigma_2 \rangle \to \sigma_2$.

---

**Step 5 — Outer while, state $\sigma_2 = \{x \mapsto -1, y \mapsto 3\}$:**

Condition: $\mathcal{B}[[y = 0]]\sigma_2$. Since $\sigma_2(y) = 3 \neq 0$, this evaluates to **false** (ff).

Apply $\text{WhF}_{\text{NS}}$ (not $\text{WhT}_{\text{NS}}$): $\langle \texttt{outer while}, \sigma_2 \rangle \to \sigma_2$.

---

### Complete derivation tree (relevant nodes only)

```
                    ⟨outer while, σ₀⟩ → σ₂
                  ┌──────────────────┤  WhT_NS  ← #1
                    ⟨inner while, σ₀⟩ → σ₂
                  ┌──────────────────┤  WhT_NS  ← #2
                    ⟨x:=x-2; y:=y+3, σ₀⟩ → σ₂    (Seq_NS, Ass_NS, Ass_NS)
                  └──────────────────┤
                    ⟨inner while, σ₂⟩ → σ₂      (WhF_NS)
                  └──────────────────┤
                    ⟨outer while, σ₂⟩ → σ₂      (WhF_NS)
```

### Conclusion

The rule $\text{WhT}_{\text{NS}}$ is applied exactly **2 times**:

1. For the **outer while-loop** at state $\sigma_0$, where the condition $y = 0$ is true.
2. For the **inner while-loop** at state $\sigma_0$, where the condition $x > 0$ is true.

After executing each while-body once, the conditions become false (inner: $x = -1 \not> 0$; outer: $y = 3 \neq 0$), so the derivation terminates via $\text{WhF}_{\text{NS}}$ — no further applications of $\text{WhT}_{\text{NS}}$ occur.
