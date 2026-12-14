# Solution to Question E

## Answer: 4

The state $\sigma_{\text{zero}}[x \mapsto 1]$ appears **4 times** in the derivation tree.

---

## Derivation

### The state in question

The initial state is $\sigma_0 = \sigma_{\text{zero}}[x \mapsto 1]$, which denotes: the zero state (mapping every variable to $0$) with the override $x \mapsto 1$. Thus:

$$\sigma_0 = \{x \mapsto 1, \ y \mapsto 0\}$$

During the derivation, two intermediate states arise:

- $\sigma_1 = \{x \mapsto -1, \ y \mapsto 0\}$ — after $x := x - 2$
- $\sigma_2 = \{x \mapsto -1, \ y \mapsto 3\}$ — after $y := y + 3$

Clearly, $\sigma_0 \neq \sigma_1$ (different $x$-value) and $\sigma_0 \neq \sigma_2$ (different $x$ and $y$ values). Therefore, $\sigma_0$ never appears on the **right** side of any transition. All appearances are on the left side.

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

### Listing all transitions containing $\sigma_0$

There are 7 transitions in total. The ones involving $\sigma_0$ (always on the left, never on the right):

| # | Transition | Appears on |
|---|------------|------------|
| 1 | $\langle \texttt{outer while}, \sigma_0 \rangle \to \sigma_2$ | Left |
| 2 | $\langle \texttt{inner while}, \sigma_0 \rangle \to \sigma_2$ | Left |
| 3 | $\langle x := x - 2 \texttt{;} \ y := y + 3, \sigma_0 \rangle \to \sigma_2$ | Left |
| 4 | $\langle x := x - 2, \sigma_0 \rangle \to \sigma_1$ | Left |

The remaining 3 transitions involve $\sigma_1$ or $\sigma_2$ only:

| # | Transition |
|---|------------|
| 5 | $\langle y := y + 3, \sigma_1 \rangle \to \sigma_2$ |
| 6 | $\langle \texttt{inner while}, \sigma_2 \rangle \to \sigma_2$ |
| 7 | $\langle \texttt{outer while}, \sigma_2 \rangle \to \sigma_2$ |

None of these contain $\sigma_0$ (on left or right).

### Conclusion

The state $\sigma_{\text{zero}}[x \mapsto 1]$ appears exactly **4 times** in the derivation tree, each time on the left side of a transition.
