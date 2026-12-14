# Solution to Question F

## Answer: 2

The state $\sigma_{\text{zero}}[x \mapsto -1]$ appears **2 times** in the derivation tree.

---

## Derivation

### The state in question

The state $\sigma_1 = \sigma_{\text{zero}}[x \mapsto -1]$ is the zero state with $x$ overridden to $-1$:

$$\sigma_1 = \{x \mapsto -1, \ y \mapsto 0\}$$

### Derivation states

The derivation involves three states:

- $\sigma_0 = \sigma_{\text{zero}}[x \mapsto 1] = \{x \mapsto 1, \ y \mapsto 0\}$ — initial state
- $\sigma_1 = \sigma_{\text{zero}}[x \mapsto -1] = \{x \mapsto -1, \ y \mapsto 0\}$ — **the state we are counting**
- $\sigma_2 = \{x \mapsto -1, \ y \mapsto 3\}$ — final state

Since $\sigma_0 \neq \sigma_1$ (different $x$) and $\sigma_2 \neq \sigma_1$ (different $y$), we only need to check which transitions involve $\sigma_1$.

### Complete derivation tree

$$\frac{
  \frac{
    \frac{
      \frac{}{\langle x := x - 2, \sigma_0 \rangle \to \sigma_1}\text{(Ass}_{\text{NS}}) \qquad
      \frac{}{\langle y := y + 3, \sigma_1 \rangle \to \sigma_2}\text{(Ass}_{\text{NS}})
    }{\langle x := x - 2 \texttt{;} \ y := y + 3, \sigma_0 \rangle \to \sigma_2}\text{(Seq}_{\text{NS}})
    \qquad
    \frac{}{\langle \texttt{inner while}, \sigma_2 \rangle \to \sigma_2}\text{(WhF}_{\text{NS}})
  }{\langle \texttt{inner while}, \sigma_0 \rangle \to \sigma_2}\text{(WhT}_{\text{NS}})
  \qquad
  \frac{}{\langle \texttt{outer while}, \sigma_2 \rangle \to \sigma_2}\text{(WhF}_{\text{NS}})
}{\langle \texttt{outer while}, \sigma_0 \rangle \to \sigma_2}\text{(WhT}_{\text{NS}})$$

### Transitions containing $\sigma_1$

There are exactly **2** transitions involving $\sigma_1$:

| # | Transition | Position of $\sigma_1$ |
|---|------------|----------------------|
| 1 | $\langle x := x - 2, \sigma_0 \rangle \to \sigma_1$ | **Right side** (result of assignment) |
| 2 | $\langle y := y + 3, \sigma_1 \rangle \to \sigma_2$ | **Left side** (input state for assignment) |

All other transitions involve only $\sigma_0$ or $\sigma_2$, never $\sigma_1$.

### Why the count is 2, not more

- $\sigma_1$ appears on the **right** of the transition $\langle x := x - 2, \sigma_0 \rangle \to \sigma_1$ once (by $\text{Ass}_{\text{NS}}$).
- $\sigma_1$ appears on the **left** of the transition $\langle y := y + 3, \sigma_1 \rangle \to \sigma_2$ once.
- $\sigma_1$ does **not** appear on both sides of the same transition (so there is no double-counting from a self-loop like $\langle \texttt{skip}, \sigma_1 \rangle \to \sigma_1$).

### Conclusion

The state $\sigma_{\text{zero}}[x \mapsto -1]$ appears exactly **2 times** in the derivation tree: once on the right side of $\langle x := x - 2, \sigma_0 \rangle \to \sigma_1$ and once on the left side of $\langle y := y + 3, \sigma_1 \rangle \to \sigma_2$.
