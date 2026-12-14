# Solution to Question C

## Answer: 1

The rule $\text{Seq}_{\text{NS}}$ is applied **1 time** in the derivation tree.

---

## Derivation

Recall the statement to execute:

$$s = \texttt{while } y = 0 \texttt{ do } \big(\texttt{while } x > 0 \texttt{ do } (x := x - 2; \ y := y + 3)\texttt{ end}\big) \texttt{ end}$$

The rule $\text{Seq}_{\text{NS}}$ is:

$$\frac{\langle s_1, \sigma \rangle \to \sigma' \quad \langle s_2, \sigma' \rangle \to \sigma''}{\langle s_1 \texttt{;} s_2, \sigma \rangle \to \sigma''} \ (\text{Seq}_{\text{NS}})$$

It applies whenever a sequential composition $s_1 \texttt{;} s_2$ is executed.

### Identifying sequences in the program

Examining the program text, the **only** statement of the form $s_1 \texttt{;} s_2$ is the inner loop body:

$$s_1 \texttt{;} s_2 = (x := x - 2) \texttt{;} (y := y + 3)$$

There are no other semicolons in the program, and no nested or outer-level sequential compositions.

### Execution count

The inner loop body $(x := x - 2 \texttt{;} \ y := y + 3)$ is executed **exactly once**. This is because:

1. The outer loop executes its body exactly once (as established in Questions A and B).
2. Within that single outer-loop iteration, the inner loop executes its body exactly once: starting from $\sigma_0 = \{x \mapsto 1, y \mapsto 0\}$, after executing the body we reach $\sigma_2 = \{x \mapsto -1, y \mapsto 3\}$, and since $\sigma_2(x) = -1 \not> 0$, the inner loop terminates via $\text{WhF}_{\text{NS}}$ — no further iteration occurs.

Therefore, the single sequential composition $(x := x - 2 \texttt{;} \ y := y + 3)$ is executed exactly once, yielding exactly one application of $\text{Seq}_{\text{NS}}$.

### The application of $\text{Seq}_{\text{NS}}$

At state $\sigma_0 = \{x \mapsto 1, y \mapsto 0\}$:

$$\frac{\langle x := x - 2, \sigma_0 \rangle \to \sigma_1 \quad \langle y := y + 3, \sigma_1 \rangle \to \sigma_2}{\langle x := x - 2 \texttt{;} \ y := y + 3, \sigma_0 \rangle \to \sigma_2} \ (\text{Seq}_{\text{NS}})$$

where $\sigma_1 = \{x \mapsto -1, y \mapsto 0\}$ and $\sigma_2 = \{x \mapsto -1, y \mapsto 3\}$.

### Complete derivation tree (relevant nodes)

```
                    ⟨outer while, σ₀⟩ → σ₂
                  ┌──────────────────┤  WhT_NS
                    ⟨inner while, σ₀⟩ → σ₂
                  ┌──────────────────┤  WhT_NS
                    ⟨x:=x-2; y:=y+3, σ₀⟩ → σ₂
                  ┌──────────────────┤  Seq_NS  ← #1
                  │  ⟨x:=x-2, σ₀⟩ → σ₁     Ass_NS
                  │  ⟨y:=y+3, σ₁⟩ → σ₂     Ass_NS
                  └──────────────────┤
                    ⟨inner while, σ₂⟩ → σ₂      (WhF_NS)
                  └──────────────────┤
                    ⟨outer while, σ₂⟩ → σ₂      (WhF_NS)
```

### Conclusion

The rule $\text{Seq}_{\text{NS}}$ is applied exactly **1 time** — for the single sequential composition in the inner while-loop body.
