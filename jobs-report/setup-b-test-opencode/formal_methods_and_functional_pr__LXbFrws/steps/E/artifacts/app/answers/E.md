# Answer to Question E

## The initial state $\sigma_{\mathrm{zero}}[x \mapsto 1]$ appears **4** times.

## Derivation

Let $\sigma_0 \equiv \sigma_{\mathrm{zero}}[x \mapsto 1]$. Explicitly:

$$\sigma_0(x) = 1, \qquad \sigma_0(y) = 0, \qquad \sigma_0(v) = 0 \text{ for all other variables } v.$$

We evaluate the statement

$$S \equiv \mathtt{while}\; y = 0 \;\mathtt{do}\; W \;\mathtt{end}$$

where $W \equiv \mathtt{while}\; x > 0 \;\mathtt{do}\; (x := x - 2;\; y := y + 3)\; \mathtt{end}$.

### States reached

1. $\sigma_0 = [x \mapsto 1,\; y \mapsto 0]$ — initial state.
2. $\sigma_1 = [x \mapsto -1,\; y \mapsto 0]$ — after executing $x := x - 2$.
3. $\sigma_2 = [x \mapsto -1,\; y \mapsto 3]$ — after executing $y := y + 3$.

Note that $\sigma_1 \neq \sigma_0$ and $\sigma_2 \neq \sigma_0$, since in both $\sigma_1$ and $\sigma_2$ the value of $x$ is $-1 \neq 1$.

### Complete list of transitions in the derivation tree

The full derivation tree consists of the following transitions $\langle s, \sigma \rangle \to \sigma'$:

| # | Transition | Rule | State $\sigma$ | State $\sigma'$ |
|---|-----------|------|----------------|-----------------|
| (a) | $\langle \mathtt{while}\; y=0\; \mathtt{do}\; W\; \mathtt{end},\; \sigma_0 \rangle \to \sigma_2$ | $\mathrm{WhT_{NS}}$ | $\sigma_0$ | $\sigma_2 \neq \sigma_0$ |
| (b) | $\langle W,\; \sigma_0 \rangle \to \sigma_2$ | $\mathrm{WhT_{NS}}$ | $\sigma_0$ | $\sigma_2 \neq \sigma_0$ |
| (c) | $\langle x := x - 2;\; y := y + 3,\; \sigma_0 \rangle \to \sigma_2$ | $\mathrm{Seq_{NS}}$ | $\sigma_0$ | $\sigma_2 \neq \sigma_0$ |
| (d) | $\langle x := x - 2,\; \sigma_0 \rangle \to \sigma_1$ | $\mathrm{Ass_{NS}}$ | $\sigma_0$ | $\sigma_1 \neq \sigma_0$ |
| (e) | $\langle y := y + 3,\; \sigma_1 \rangle \to \sigma_2$ | $\mathrm{Ass_{NS}}$ | $\sigma_1 \neq \sigma_0$ | $\sigma_2 \neq \sigma_0$ |
| (f) | $\langle W,\; \sigma_2 \rangle \to \sigma_2$ | $\mathrm{WhF_{NS}}$ | $\sigma_2 \neq \sigma_0$ | $\sigma_2 \neq \sigma_0$ |
| (g) | $\langle \mathtt{while}\; y=0\; \mathtt{do}\; W\; \mathtt{end},\; \sigma_2 \rangle \to \sigma_2$ | $\mathrm{WhF_{NS}}$ | $\sigma_2 \neq \sigma_0$ | $\sigma_2 \neq \sigma_0$ |

### Counting appearances of $\sigma_0$

- **On the left side** (input state $\sigma$): transitions (a), (b), (c), and (d) all have $\sigma = \sigma_0$. That is **4** appearances.
- **On the right side** (output state $\sigma'$): none of the transitions yield $\sigma_0$ as the output state. The output states are only $\sigma_1 = [x \mapsto -1, y \mapsto 0]$ and $\sigma_2 = [x \mapsto -1, y \mapsto 3]$. That is **0** appearances.

### Total count

$$4 + 0 = 4$$

## Complete derivation tree with state labels

```
  (g) (WhF_NS)          σ₂  →  σ₂  [outer loop terminates]
  ┌──────────────────────────────────
  (a) (WhT_NS)          σ₀  →  σ₂  [outer loop: y=0 is true]  ← σ₀ on left ✓
  ┌──────────────────────────────────
  (b) (WhT_NS)          σ₀  →  σ₂  [inner loop: x>0 is true]   ← σ₀ on left ✓
  ┌──────────────────────────────────
  (c) (Seq_NS)          σ₀  →  σ₂  [sequence execution]        ← σ₀ on left ✓
  ┌───────────────────┬────────────────────
  (d) (Ass_NS)        (e) (Ass_NS)
  σ₀  →  σ₁             σ₁  →  σ₂   ← σ₀ on left ✓, but neither σ₁ nor σ₂ equals σ₀
```

## Conclusion

The initial state $\sigma_{\mathrm{zero}}[x \mapsto 1]$ appears exactly **4** times in the derivation tree — once as the input state for each of the four nested sub-derivations at the top of the tree. It never appears on the right-hand side of any transition because $x$ is changed to $-1$ in the very first assignment and never returns to $1$.
