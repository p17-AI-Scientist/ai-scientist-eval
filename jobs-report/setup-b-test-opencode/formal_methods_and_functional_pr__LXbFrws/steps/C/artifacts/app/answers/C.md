# Answer to Question C

## The rule $\mathrm{Seq_{NS}}$ is applied **1** time.

## Derivation

We evaluate the statement

$$S \equiv \mathtt{while}\; y = 0 \;\mathtt{do}\; W \;\mathtt{end}$$

starting from the state $\sigma_0 = [x \mapsto 1,\; y \mapsto 0]$, and

$$W \equiv \mathtt{while}\; x > 0 \;\mathtt{do}\; B \;\mathtt{end}$$

where the body $B$ is the sequence:

$$B \equiv (x := x - 2;\; y := y + 3)$$

### The sequence rule in the derivation

The $\mathrm{Seq_{NS}}$ rule is applied exactly once — when evaluating the body $B$ of the inner loop on its single iteration:

$$\frac{\langle x := x - 2,\; \sigma_0 \rangle \to \sigma_1 \qquad \langle y := y + 3,\; \sigma_1 \rangle \to \sigma_2}{\langle x := x - 2;\; y := y + 3,\; \sigma_0 \rangle \to \sigma_2} \quad (\mathrm{Seq_{NS}})$$

### Why only once?

The rule $\mathrm{Seq_{NS}}$ corresponds structurally to a sequencing construct `s₁; s₂` that is *executed*. The program contains exactly one sequence construct — namely, the body of the inner while loop. That body is executed exactly once: starting from $x = 1$, the assignment $x := x - 2$ sets $x = -1$, so the inner loop condition $x > 0$ becomes false and the loop terminates. Since the body is never re-entered, the $\mathrm{Seq_{NS}}$ rule is applied exactly once.

In general, $\mathrm{Seq_{NS}}$ is applied **once per execution** of a sequence. Since the only sequence in the program is executed a single time, the count is 1.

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
                         (Seq_NS)  ← applied exactly here, once  ← 1
                         ─────────────────────────────
                         ┌───────────────────┬────────────────────
                        (Ass_NS)             (Ass_NS)
                         x := x-2             y := y+3
```

## Conclusion

The rule $\mathrm{Seq_{NS}}$ is applied exactly **1** time, corresponding to the single execution of the only sequence construct in the program: `x := x - 2; y := y + 3`.
