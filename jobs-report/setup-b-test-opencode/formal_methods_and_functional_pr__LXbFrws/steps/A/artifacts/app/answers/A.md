# Answer to Question A

## The rule $\mathrm{WhF_{NS}}$ is applied **2** times.

## Derivation

We evaluate the statement

$$S \equiv \mathtt{while}\; y = 0 \;\mathtt{do}\; W \;\mathtt{end}$$

starting from the state $\sigma_0 = [x \mapsto 1,\; y \mapsto 0]$, where $\sigma_0(v) = 0$ for all other variables $v$, and

$$W \equiv \mathtt{while}\; x > 0 \;\mathtt{do}\; (x := x - 2;\; y := y + 3)\; \mathtt{end}$$

### Step 1: Outer loop condition in $\sigma_0$

Since $\sigma_0(y) = 0$, we have $\mathcal{B}[\![y = 0]\!]\sigma_0 = \mathbf{tt}$.
We apply $\mathrm{WhT_{NS}}$ for the outer loop and must evaluate $\langle W, \sigma_0 \rangle \to \sigma_2$.

### Step 2: Inner loop condition in $\sigma_0$

Since $\sigma_0(x) = 1 > 0$, we have $\mathcal{B}[\![x > 0]\!]\sigma_0 = \mathbf{tt}$.
We apply $\mathrm{WhT_{NS}}$ for the inner loop and must evaluate
$\langle x := x - 2;\; y := y + 3,\; \sigma_0 \rangle \to \sigma_2$.

### Step 3: Sequence evaluation

By the sequencing rule $\mathrm{Seq_{NS}}$:

1. **First assignment.** $\mathcal{A}[\![x - 2]\!]\sigma_0 = \sigma_0(x) - 2 = 1 - 2 = -1$.
   By the assignment rule $\mathrm{Ass_{NS}}$:
   $$\sigma_1 = \sigma_0[x \mapsto -1] = [x \mapsto -1,\; y \mapsto 0]$$

2. **Second assignment.** $\mathcal{A}[\![y + 3]\!]\sigma_1 = \sigma_1(y) + 3 = 0 + 3 = 3$.
   By the assignment rule $\mathrm{Ass_{NS}}$:
   $$\sigma_2 = \sigma_1[y \mapsto 3] = [x \mapsto -1,\; y \mapsto 3]$$

### Step 4: Inner loop condition in $\sigma_2$ — **first $\mathrm{WhF_{NS}}$**

Since $\sigma_2(x) = -1 \nleq 0$, we have $\mathcal{B}[\![x > 0]\!]\sigma_2 = \mathbf{ff}$.
We apply $\mathrm{WhF_{NS}}$ for the **inner** loop:

$$\frac{}{\langle W,\; \sigma_2 \rangle \to \sigma_2} \quad \mathcal{B}[\![x > 0]\!]\sigma_2 = \mathbf{ff}$$

This is the **first** application of $\mathrm{WhF_{NS}}$.

### Step 5: Outer loop condition in $\sigma_2$ — **second $\mathrm{WhF_{NS}}$**

Since $\sigma_2(y) = 3 \neq 0$, we have $\mathcal{B}[\![y = 0]\!]\sigma_2 = \mathbf{ff}$.
We apply $\mathrm{WhF_{NS}}$ for the **outer** loop:

$$\frac{}{\langle \mathtt{while}\; y=0 \;\mathtt{do}\; W \;\mathtt{end},\; \sigma_2 \rangle \to \sigma_2} \quad \mathcal{B}[\![y=0]\!]\sigma_2 = \mathbf{ff}$$

This is the **second** application of $\mathrm{WhF_{NS}}$.

### Final state

$$\langle S,\; \sigma_0 \rangle \to \sigma_2 = [x \mapsto -1,\; y \mapsto 3]$$

## Complete derivation tree

```
                                      (WhF_NS)  [call 2]
                                     ────────────────────
                                     ┌────────────────────────────────
                                  (WhT_NS)                     [call 1]
                                  ───────────────────────────────
                                  ┌────────────────────────────────────
                               (WhF_NS)            [call 1]
                               ───────────────────
                               ┌────────────────────────────────
                            (WhT_NS)                   [call 1]
                            ─────────────────────────────
                            ┌────────────────────────────────────────
                         (Seq_NS)
                         ─────────────────────────────
                         ┌───────────────────┬────────────────────
                        (Ass_NS)             (Ass_NS)
                         x := x-2             y := y+3
```

## Conclusion

The rule $\mathrm{WhF_{NS}}$ is applied exactly **2** times:

- **Once** for the **inner** while loop (when the state reaches $[x \mapsto -1,\; y \mapsto 3]$,
  so the condition $x > 0$ evaluates to false).
- **Once** for the **outer** while loop (in the same state, so the condition $y = 0$ evaluates to false).
