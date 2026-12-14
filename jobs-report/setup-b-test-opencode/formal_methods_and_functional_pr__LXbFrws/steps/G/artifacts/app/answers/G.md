# Answer to Question G

## The state $\sigma_{\mathrm{zero}}[x \mapsto -1][y \mapsto 3]$ appears **8** times.

## Derivation

Let us name the three states that appear in the derivation:

$$\sigma_0 = [x \mapsto 1,\; y \mapsto 0]$$
$$\sigma_1 = [x \mapsto -1,\; y \mapsto 0]$$
$$\sigma_2 = [x \mapsto -1,\; y \mapsto 3]$$

The state in question is $\sigma_2$.

### The complete derivation tree

The full derivation tree, with the corresponding transition $\langle s, \sigma \rangle \to \sigma'$ annotated for each node, is:

```
                                      (g)  (WhT_NS)
                              ⟨ outer_while, σ₀ ⟩ → σ₂
                                 ┌──────────────────────────────────
                              (a)  (WhT_NS)
                          ⟨ W, σ₀ ⟩ → σ₂
                            ┌────────────────────────────────────
                            ┌───────────────────────────(f) (WhF_NS)
                            │              ⟨ W, σ₂ ⟩ → σ₂
                            │             ───────────────────────
                            │             ┌───────────────────────(e) (WhF_NS)
                            │             │         ⟨ W, σ₂ ⟩ → σ₂
                            │             │        ────────────────────
                            │             │     (b) (WhT_NS)
                            │             │  ⟨ W_inner_body, σ₀ ⟩ → σ₂
                            │             │     ┌──────────────────────────
                            │             │     ┌────────────────────(d) (Seq_NS)
                            │             │     │    ⟨ x:=x-2; y:=y+3, σ₀ ⟩ → σ₂
                            │             │     │     ┌───────────────────────
                            │             │     │     ┌─────────────┬───────────────────
                            │             │     │    (c)         (b') (Ass_NS)
                            │             │     │  ⟨ y:=y+3, σ₁ ⟩ → σ₂
                            │             │     │     ───────────────
                            │             │     │
                            │             │     │    (c') (Ass_NS)
                            │             │     │  ⟨ x:=x-2, σ₀ ⟩ → σ₁
                            │             │     │     ───────────────
                            │             └─────┘
                            └─────────────┘
```

Here are the **7 transitions** explicitly listed, with $\sigma_2$ appearances marked:

| # | Transition | Rule | Input | Output | σ₂ on left? | σ₂ on right? |
|---|-----------|------|-------|--------|:-----------:|:------------:|
| (a) | $\langle W,\; \sigma_0 \rangle \to \mathbf{\sigma_2}$ | $\mathrm{WhT_{NS}}$ | $\sigma_0$ | $\sigma_2$ | — | **✓** |
| (b) | $\langle \text{inner body},\; \sigma_0 \rangle \to \mathbf{\sigma_2}$ | $\mathrm{WhT_{NS}}$ | $\sigma_0$ | $\sigma_2$ | — | **✓** |
| (c) | $\langle x:=x-2;\;y:=y+3,\; \sigma_0 \rangle \to \mathbf{\sigma_2}$ | $\mathrm{Seq_{NS}}$ | $\sigma_0$ | $\sigma_2$ | — | **✓** |
| (c') | $\langle x:=x-2,\; \sigma_0 \rangle \to \sigma_1$ | $\mathrm{Ass_{NS}}$ | $\sigma_0$ | $\sigma_1$ | — | — |
| (b') | $\langle y:=y+3,\; \sigma_1 \rangle \to \mathbf{\sigma_2}$ | $\mathrm{Ass_{NS}}$ | $\sigma_1$ | $\sigma_2$ | — | **✓** |
| (f) | $\langle W,\; \mathbf{\sigma_2} \rangle \to \mathbf{\sigma_2}$ | $\mathrm{WhF_{NS}}$ | $\sigma_2$ | $\sigma_2$ | **✓** | **✓** |
| (g) | $\langle \mathtt{outer\;while},\; \mathbf{\sigma_2} \rangle \to \mathbf{\sigma_2}$ | $\mathrm{WhF_{NS}}$ | $\sigma_2$ | $\sigma_2$ | **✓** | **✓** |

### Counting appearances of $\sigma_2$

- **On the left side** (input state): transitions (f) and (g). That is **2** appearances.

- **On the right side** (output state): transitions (a), (b), (c), (b'), (f), and (g). That is **6** appearances.

### Total count

$$2 + 6 = 8$$

### Detailed breakdown

The state $\sigma_2$ appears on the **right side** in 6 places:

1. **(a)** The inner while loop (at $\sigma_0$) yields $\sigma_2$ as its result.
2. **(b)** The body of the inner while loop is itself a while loop; its body (the sequence) yields $\sigma_2$.
3. **(c)** The sequence `x := x - 2; y := y + 3` yields $\sigma_2$.
4. **(b')** The second assignment `y := y + 3` yields $\sigma_2$ as its output.
5. **(f)** The inner while loop, when the condition is false (at $\sigma_2$), returns $\sigma_2$ to itself.
6. **(g)** The outer while loop, when the condition is false (at $\sigma_2$), returns $\sigma_2$ to itself.

And on the **left side** in 2 places:

1. **(f)** The inner while loop is evaluated *in* state $\sigma_2$ (condition is false).
2. **(g)** The outer while loop is evaluated *in* state $\sigma_2$ (condition is false).

Note that transitions (f) and (g) are the two $\mathrm{WhF_{NS}}$ rules, where the state is both the input and output of the transition, so $\sigma_2$ contributes **two** appearances for each.

### Complete derivation tree with state labels

```
  (g)  (WhT_NS)                    σ₀  →  σ₂  [R]   ← outer loop
  ┌───────────────────────────────────────────────
  (a)  (WhT_NS)                    σ₀  →  σ₂  [R]   ← inner loop
  ┌───────────────────────────────────────────────
  (f)  (WhF_NS)                    σ₂  →  σ₂  [L,R] ← inner loop exits
  ┌───────────────────────────────────────────────
  (b)  (WhT_NS)                    σ₀  →  σ₂  [R]   ← sequence via while
  ┌───────────────────────────────────────────────
  (c)  (Seq_NS)                    σ₀  →  σ₂  [R]   ← sequence
  ┌───────────────────┬───────────────────────
  (c') (Ass_NS)       (b') (Ass_NS)
  σ₀  →  σ₁            σ₁  →  σ₂  [R]
```

Bracketed annotations indicate which side of which transition $\sigma_2$ appears on:
- [R] = once on the right
- [L,R] = once on the left and once on the right (= 2 appearances)

Counting all [R] occurrences: (a), (b), (c), (b'), (f), (g) = **6**
Counting all [L] occurrences: (f), (g) = **2**
**Total: 8**

## Conclusion

The state $\sigma_{\mathrm{zero}}[x \mapsto -1][y \mapsto 3]$ appears exactly **8** times in the derivation tree: six times as an output state and two times as an input state.
