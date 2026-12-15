# Solution: Count of Appearances of $\sigma_{\text{zero}}[x \mapsto 1]$ in the Derivation Tree

## The Initial State

The initial state is $\sigma_0 = \sigma_{\text{zero}}[x \mapsto 1]$, where $\sigma_{\text{zero}}(v) = 0$ for every variable $v$. Thus:

$$\sigma_0(x) = 1, \quad \sigma_0(y) = 0.$$

The state that never changes from $\sigma_{\text{zero}}$ itself is $\sigma_0$ (i.e., $\sigma_{\text{zero}}[x \mapsto 1]$). We need to count how many times this exact state appears in the derivation tree.

## Derivation Tree Reconstructed from Part A

Starting from $\sigma_0$, the statement is:

$$S \equiv \texttt{while } y = 0 \texttt{ do } W \texttt{ end}$$

where $W \equiv \texttt{while } x > 0 \texttt{ do } B \texttt{ end}$ and $B \equiv (x := x - 2 \texttt{;} \ y := y + 3)$.

### Intermediate States

During execution, two new states are produced:

- After $x := x - 2$ from $\sigma_0$: $\mathcal{A}[[x - 2]]\sigma_0 = 1 - 2 = -1$, so $\sigma_{1a} = \sigma_0[x \mapsto -1]$ with $\sigma_{1a}(x) = -1$ and $\sigma_{1a}(y) = 0$.
- After $y := y + 3$ from $\sigma_{1a}$: $\mathcal{A}[[y + 3]]\sigma_{1a} = 0 + 3 = 3$, so $\sigma_1 = \sigma_{1a}[y \mapsto 3]$ with $\sigma_1(x) = -1$ and $\sigma_1(y) = 3$.

All three states are distinct:
$$\sigma_0 = \{x \mapsto 1, y \mapsto 0\}, \quad \sigma_{1a} = \{x \mapsto -1, y \mapsto 0\}, \quad \sigma_1 = \{x \mapsto -1, y \mapsto 3\}.$$

### Tree Structure

The derivation tree has exactly 7 rule applications (nodes). Each node has one conclusion judgment (a state on the left of $\to$). A premise of a parent node is identical to the conclusion of its child node, so we count each unique judgment exactly once.

```
                                    T1: Outer WhT_NS
                             /---------------------------\
                          T2: Inner                      T3: Outer WhF_NS
                     WhT_NS                              |
                  /------------\                     (no premises)
            T4: Seq_NS        T5: Inner WhF_NS
          /-----------\       (no premises)
     T6: Ass_NS   T7: Ass_NS
     (x)          (y)
```

### Listing All Nodes and Their States

| Node | Rule | State in Conclusion (left of $\to$) | Is $\sigma_0$? |
|------|------|--------------------------------------|----------------|
| T1 | WhT$_{\text{NS}}$ (outer) | $\langle \texttt{while } y{=}0 \texttt{ do } W, \sigma_0 \rangle \to \sigma_1$ | **Yes** |
| T2 | WhT$_{\text{NS}}$ (inner) | $\langle \texttt{while } x{>}0 \texttt{ do } B, \sigma_0 \rangle \to \sigma_1$ | **Yes** |
| T3 | WhF$_{\text{NS}}$ (outer) | $\langle \texttt{while } y{=}0 \texttt{ do } W, \sigma_1 \rangle \to \sigma_1$ | No ($\sigma_1$) |
| T4 | Seq$_{\text{NS}}$ | $\langle x{:}{=}x{-}2 \texttt{;} y{:}{=}y{+}3, \sigma_0 \rangle \to \sigma_1$ | **Yes** |
| T5 | WhF$_{\text{NS}}$ (inner) | $\langle \texttt{while } x{>}0 \texttt{ do } B, \sigma_1 \rangle \to \sigma_1$ | No ($\sigma_1$) |
| T6 | Ass$_{\text{NS}}$ (x) | $\langle x{:}{=}x{-}2, \sigma_0 \rangle \to \sigma_{1a}$ | **Yes** |
| T7 | Ass$_{\text{NS}}$ (y) | $\langle y{:}{=}y{+}3, \sigma_{1a} \rangle \to \sigma_1$ | No ($\sigma_{1a}$) |

None of the right sides of any judgment contain $\sigma_0$ (they are all $\sigma_1$ or $\sigma_{1a}$).

### Counting

$\sigma_0 = \sigma_{\text{zero}}[x \mapsto 1]$ appears on the **left side** of exactly **4** nodes in the derivation tree:

1. **T1** — The root WhT$_{\text{NS}}$ rule for the outer loop: $\langle \texttt{while } y{=}0 \texttt{ do } W, \sigma_0 \rangle \to \sigma_1$.
2. **T2** — The inner WhT$_{\text{NS}}$ rule: $\langle \texttt{while } x{>}0 \texttt{ do } B, \sigma_0 \rangle \to \sigma_1$.
3. **T4** — The Seq$_{\text{NS}}$ rule: $\langle x{:}{=}x{-}2 \texttt{;} y{:}{=}y{+}3, \sigma_0 \rangle \to \sigma_1$.
4. **T6** — The Ass$_{\text{NS}}$ rule for $x$: $\langle x{:}{=}x{-}2, \sigma_0 \rangle \to \sigma_{1a}$.

$\sigma_0$ never appears on the right side of any judgment.

## Answer

$\boxed{4}$
