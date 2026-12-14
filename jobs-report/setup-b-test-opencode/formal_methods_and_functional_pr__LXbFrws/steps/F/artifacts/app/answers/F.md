# Answer to Question F

## The state $\sigma_{\mathrm{zero}}[x \mapsto -1]$ appears **2** times.

## Derivation

Let $\sigma_0 \equiv \sigma_{\mathrm{zero}}[x \mapsto 1]$ and let us track all intermediate states.

Explicitly:
$$\sigma_0(x) = 1,\quad \sigma_0(y) = 0$$
$$\sigma_1(x) = -1,\quad \sigma_1(y) = 0$$
$$\sigma_2(x) = -1,\quad \sigma_2(y) = 3$$

The state in question is $\sigma_1 = \sigma_{\mathrm{zero}}[x \mapsto -1]$ — that is, $x = -1$ and $y = 0$.

### Complete list of transitions

The derivation tree consists of the following transitions:

| # | Transition | Rule | Input $\sigma$ | Output $\sigma'$ | Matches $\sigma_1$? |
|---|-----------|------|----------------|------------------|---------------------|
| (a) | $\langle \mathtt{while}\; y{=}0\; \mathtt{do}\; W\; \mathtt{end},\; \sigma_0 \rangle \to \sigma_2$ | $\mathrm{WhT_{NS}}$ | $\sigma_0$ | $\sigma_2$ | Neither |
| (b) | $\langle W,\; \sigma_0 \rangle \to \sigma_2$ | $\mathrm{WhT_{NS}}$ | $\sigma_0$ | $\sigma_2$ | Neither |
| (c) | $\langle x{:=}x{-}2;\; y{:=}y{+}3,\; \sigma_0 \rangle \to \sigma_2$ | $\mathrm{Seq_{NS}}$ | $\sigma_0$ | $\sigma_2$ | Neither |
| **(d)** | $\langle x := x - 2,\; \sigma_0 \rangle \to \mathbf{\sigma_1}$ | $\mathrm{Ass_{NS}}$ | $\sigma_0$ | **$\sigma_1$** | **Right side ✓** |
| **(e)** | $\langle y := y + 3,\; \mathbf{\sigma_1} \rangle \to \sigma_2$ | $\mathrm{Ass_{NS}}$ | **$\sigma_1$** | $\sigma_2$ | **Left side ✓** |
| (f) | $\langle W,\; \sigma_2 \rangle \to \sigma_2$ | $\mathrm{WhF_{NS}}$ | $\sigma_2$ | $\sigma_2$ | Neither |
| (g) | $\langle \mathtt{while}\; y{=}0\; \mathtt{do}\; W\; \mathtt{end},\; \sigma_2 \rangle \to \sigma_2$ | $\mathrm{WhF_{NS}}$ | $\sigma_2$ | $\sigma_2$ | Neither |

### Counting appearances of $\sigma_1 = \sigma_{\mathrm{zero}}[x \mapsto -1]$

- **On the left side** (input state): transition (e) — $\langle y := y + 3,\; \sigma_1 \rangle \to \sigma_2$. That is **1** appearance.
- **On the right side** (output state): transition (d) — $\langle x := x - 2,\; \sigma_0 \rangle \to \sigma_1$. That is **1** appearance.

### Total count

$$1 + 1 = 2$$

### Why not more?

The state $\sigma_1$ differs from $\sigma_0$ (different $x$ value) and from $\sigma_2$ (different $y$ value). It is produced exactly once — as the result of the first assignment — and consumed exactly once — as the starting point of the second assignment in the same sequence. No other transition uses or produces $\sigma_1$.

## Complete derivation tree with state labels

```
  (g) (WhF_NS)          σ₂  →  σ₂  [outer loop terminates]
  ┌──────────────────────────────────
  (a) (WhT_NS)          σ₀  →  σ₂  [outer loop enters]
  ┌──────────────────────────────────
  (b) (WhT_NS)          σ₀  →  σ₂  [inner loop enters]
  ┌──────────────────────────────────
  (c) (Seq_NS)          σ₀  →  σ₂  [sequence]
  ┌───────────────────┬────────────────────
  (d) (Ass_NS)        (e) (Ass_NS)
  σ₀  →  σ₁  [✓]     σ₁ [✓]  →  σ₂
```

The two checkmarks indicate the two appearances of $\sigma_{\mathrm{zero}}[x \mapsto -1]$: once on the right of (d) and once on the left of (e).

## Conclusion

The state $\sigma_{\mathrm{zero}}[x \mapsto -1]$ appears exactly **2** times in the derivation tree — once as the output state of the first assignment and once as the input state of the second assignment.
