# Solution to Question D

## Answer: 2

The rule $\text{Ass}_{\text{NS}}$ is applied **2 times** in the derivation tree.

---

## Derivation

Recall the statement to execute:

$$s = \texttt{while } y = 0 \texttt{ do } \big(\texttt{while } x > 0 \texttt{ do } (x := x - 2; \ y := y + 3)\texttt{ end}\big) \texttt{ end}$$

The assignment rule $\text{Ass}_{\text{NS}}$ is:

$$\frac{}{\langle x \texttt{ := } e, \sigma \rangle \to \sigma[x \mapsto \mathcal{A}[[e]]\sigma]} \ (\text{Ass}_{\text{NS}})$$

It is applied for each assignment statement that is executed.

### Identifying assignment statements in the program

The program contains exactly two assignment statements, both within the inner loop body:

1. $x := x - 2$
2. $y := y + 3$

There are no other assignment statements in the program (the conditions $y = 0$ and $x > 0$ are boolean expressions — they do not involve assignments).

### Execution of each assignment

The inner loop body $(x := x - 2 \texttt{;} \ y := y + 3)$ executes **exactly once** (as established in Questions A, B, and C). During this single execution:

**First assignment:** $\langle x := x - 2, \sigma_0 \rangle \to \sigma_1$

$$\mathcal{A}[[x - 2]]\sigma_0 = \sigma_0(x) - 2 = 1 - 2 = -1$$

$$\sigma_1 = \sigma_0[x \mapsto -1] = \{x \mapsto -1, \ y \mapsto 0\}$$

> **$\text{Ass}_{\text{NS}}$ application #1**

**Second assignment:** $\langle y := y + 3, \sigma_1 \rangle \to \sigma_2$

$$\mathcal{A}[[y + 3]]\sigma_1 = \sigma_1(y) + 3 = 0 + 3 = 3$$

$$\sigma_2 = \sigma_1[y \mapsto 3] = \{x \mapsto -1, \ y \mapsto 3\}$$

> **$\text{Ass}_{\text{NS}}$ application #2**

### Complete derivation tree (relevant nodes)

```
                    ⟨outer while, σ₀⟩ → σ₂
                  ┌──────────────────┤  WhT_NS
                    ⟨inner while, σ₀⟩ → σ₂
                  ┌──────────────────┤  WhT_NS
                    ⟨x:=x-2; y:=y+3, σ₀⟩ → σ₂
                  ┌──────────────────┤  Seq_NS
                  │  ⟨x:=x-2, σ₀⟩ → σ₁     Ass_NS  ← #1
                  │                      (σ₁ = {x↦-1, y↦0})
                  │  ⟨y:=y+3, σ₁⟩ → σ₂     Ass_NS  ← #2
                  │                      (σ₂ = {x↦-1, y↦3})
                  └──────────────────┤
                    ⟨inner while, σ₂⟩ → σ₂      (WhF_NS)
                  └──────────────────┤
                    ⟨outer while, σ₂⟩ → σ₂      (WhF_NS)
```

### Conclusion

The rule $\text{Ass}_{\text{NS}}$ is applied exactly **2 times**:

1. For $x := x - 2$ at state $\sigma_0$, computing $1 - 2 = -1$.
2. For $y := y + 3$ at state $\sigma_1$, computing $0 + 3 = 3$.

No other assignments appear in the program, and no additional iterations of the inner loop occur.
