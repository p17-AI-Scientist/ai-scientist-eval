# Answer to Question B

## The rule $\mathrm{WhT_{NS}}$ is applied **2** times.

## Derivation

We evaluate the statement

$$S \equiv \mathtt{while}\; y = 0 \;\mathtt{do}\; W \;\mathtt{end}$$

starting from the state $\sigma_0 = [x \mapsto 1,\; y \mapsto 0]$, where $\sigma_0(v) = 0$ for all other variables $v$, and

$$W \equiv \mathtt{while}\; x > 0 \;\mathtt{do}\; (x := x - 2;\; y := y + 3)\; \mathtt{end}$$

### Step 1: Outer loop condition in $\sigma_0$

Since $\sigma_0(y) = 0$, we have $\mathcal{B}[\![y = 0]\!]\sigma_0 = \mathbf{tt}$.
We apply $\mathrm{WhT_{NS}}$ for the **outer** loop.

This is the **first** application of $\mathrm{WhT_{NS}}$.

The rule requires us to evaluate $\langle W, \sigma_0 \rangle \to \sigma_2$.

### Step 2: Inner loop condition in $\sigma_0$

Since $\sigma_0(x) = 1 > 0$, we have $\mathcal{B}[\![x > 0]\!]\sigma_0 = \mathbf{tt}$.
We apply $\mathrm{WhT_{NS}}$ for the **inner** loop.

This is the **second** application of $\mathrm{WhT_{NS}}$.

The rule requires us to evaluate
$\langle x := x - 2;\; y := y + 3,\; \sigma_0 \rangle \to \sigma_2$.

### Step 3: Sequence evaluation (after entering the inner loop body once)

1. $\mathcal{A}[\![x - 2]\!]\sigma_0 = 1 - 2 = -1$, so $\sigma_1 = [x \mapsto -1,\; y \mapsto 0]$.
2. $\mathcal{A}[\![y + 3]\!]\sigma_1 = 0 + 3 = 3$, so $\sigma_2 = [x \mapsto -1,\; y \mapsto 3]$.

### Step 4: Inner loop condition in $\sigma_2$ — exits

Since $\sigma_2(x) = -1 \nleq 0$, we have $\mathcal{B}[\![x > 0]\!]\sigma_2 = \mathbf{ff}$.
We apply $\mathrm{WhF_{NS}}$ for the inner loop.

### Step 5: Outer loop condition in $\sigma_2$ — exits

Since $\sigma_2(y) = 3 \neq 0$, we have $\mathcal{B}[\![y = 0]\!]\sigma_2 = \mathbf{ff}$.
We apply $\mathrm{WhF_{NS}}$ for the outer loop.

**No further applications of $\mathrm{WhT_{NS}}$ occur**, because both loop conditions are now false. The key observation is that the inner body is executed exactly **once**: starting from $x = 1$ and decrementing by $2$, the variable $x$ jumps directly to $-1$, skipping $0$ entirely. If $x$ started at an even value such as $2$ or $4$, the body would execute more times and there would be additional $\mathrm{WhT_{NS}}$ applications for the inner loop.

## Complete derivation tree

```
                                      (WhF_NS)  [outer loop exits]
                                     ────────────────────
                                     ┌────────────────────────────────
                                  (WhT_NS)  [outer loop enters]  ← 1
                                  ───────────────────────────────
                                  ┌────────────────────────────────────
                               (WhF_NS)   [inner loop exits]
                               ───────────────────
                               ┌────────────────────────────────
                            (WhT_NS)      [inner loop enters]   ← 2
                            ─────────────────────────────
                            ┌────────────────────────────────────────
                         (Seq_NS)
                         ─────────────────────────────
                         ┌───────────────────┬────────────────────
                        (Ass_NS)             (Ass_NS)
```

## Conclusion

The rule $\mathrm{WhT_{NS}}$ is applied exactly **2** times:

- **Once** for the **outer** while loop in the initial state $\sigma_0$ (condition $y = 0$ is true).
- **Once** for the **inner** while loop in the same initial state $\sigma_0$ (condition $x > 0$ is true).

The inner loop body executes exactly once because $x$ starts at $1$ and is decremented by $2$, reaching $-1$ without ever hitting $0$ again. After that single iteration both loop conditions are false and both loops terminate via $\mathrm{WhF_{NS}}$.
