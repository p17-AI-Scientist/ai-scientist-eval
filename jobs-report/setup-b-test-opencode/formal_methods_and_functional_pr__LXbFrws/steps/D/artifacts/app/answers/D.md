# Answer to Question D

## The rule $\mathrm{Ass_{NS}}$ is applied **2** times.

## Derivation

We evaluate the statement

$$S \equiv \mathtt{while}\; y = 0 \;\mathtt{do}\; W \;\mathtt{end}$$

starting from the state $\sigma_0 = [x \mapsto 1,\; y \mapsto 0]$, and

$$W \equiv \mathtt{while}\; x > 0 \;\mathtt{do}\; B \;\mathtt{end}$$

where the body $B$ is the sequence:

$$B \equiv (x := x - 2;\; y := y + 3)$$

### Assignments executed

The assignment rule $\mathrm{Ass_{NS}}$ is applied once for **each assignment statement that is executed**. In the inner loop body there are two assignments:

1. **$x := x - 2$** in state $\sigma_0$:
   $$\frac{}{\langle x := x - 2,\; \sigma_0 \rangle \to \sigma_0[x \mapsto \mathcal{A}[\![x - 2]\!]\sigma_0]} \quad (\mathrm{Ass_{NS}})$$
   $$\mathcal{A}[\![x - 2]\!]\sigma_0 = \sigma_0(x) - 2 = 1 - 2 = -1,\quad \sigma_1 = [x \mapsto -1,\; y \mapsto 0]$$

2. **$y := y + 3$** in state $\sigma_1$:
   $$\frac{}{\langle y := y + 3,\; \sigma_1 \rangle \to \sigma_1[y \mapsto \mathcal{A}[\![y + 3]\!]\sigma_1]} \quad (\mathrm{Ass_{NS}})$$
   $$\mathcal{A}[\![y + 3]\!]\sigma_1 = \sigma_1(y) + 3 = 0 + 3 = 3,\quad \sigma_2 = [x \mapsto -1,\; y \mapsto 3]$$

### Why only twice?

The inner loop body is executed exactly once (the body is never re-entered because $x$ drops from $1$ to $-1$, bypassing $0$). Therefore exactly two assignments are executed, giving exactly two applications of $\mathrm{Ass_{NS}}$. No other assignments exist anywhere in the program.

## Complete derivation tree

```
                                      (WhF_NS)  [outer loop: y = 0 is false]
                                     ────────────────────
                                     ┌────────────────────────────────
                                  (WhT_NS)  [outer loop: y = 0 is true]
                                  ───────────────────────────────
                                  ┌────────────────────────────────────
                               (WhF_NS)   [inner loop: x > 0 is false]
                               ───────────────────
                               ┌────────────────────────────────
                            (WhT_NS)      [inner loop: x > 0 is true]
                            ─────────────────────────────
                            ┌────────────────────────────────────────
                         (Seq_NS)
                         ─────────────────────────────
                         ┌───────────────────┬────────────────────
                        (Ass_NS)             (Ass_NS)   ← 2 times
                         x := x-2             y := y+3
```

## Conclusion

The rule $\mathrm{Ass_{NS}}$ is applied exactly **2** times — once for each of the two assignment statements (`x := x - 2` and `y := y + 3`) in the inner loop body, which is executed exactly once.
