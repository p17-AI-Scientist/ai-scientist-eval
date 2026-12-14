# Solution to Question G

## Answer: 8

The state $\sigma_{\text{zero}}[x \mapsto -1][y \mapsto 3]$ appears **8 times** in the derivation tree.

---

## Derivation

### The state in question

The state $\sigma_2 = \sigma_{\text{zero}}[x \mapsto -1][y \mapsto 3]$ is the zero state with $x$ overridden to $-1$ and $y$ overridden to $3$:

$$\sigma_2 = \{x \mapsto -1, \ y \mapsto 3\}$$

### Derivation states

The derivation involves three distinct states:

- $\sigma_0 = \sigma_{\text{zero}}[x \mapsto 1] = \{x \mapsto 1, \ y \mapsto 0\}$ — initial state
- $\sigma_1 = \sigma_{\text{zero}}[x \mapsto -1] = \{x \mapsto -1, \ y \mapsto 0\}$ — after first assignment
- $\sigma_2 = \sigma_{\text{zero}}[x \mapsto -1][y \mapsto 3] = \{x \mapsto -1, \ y \mapsto 3\}$ — final state (the one we are counting)

Since $\sigma_0 \neq \sigma_2$ (different $x$ and $y$) and $\sigma_1 \neq \sigma_2$ (different $y$), no other transition can involve $\sigma_2$.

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

### Counting appearances of $\sigma_2$

There are 7 transitions in the derivation tree. We check each for $\sigma_2$ on the left and/or right:

| # | Transition | $\sigma_2$ on left? | $\sigma_2$ on right? | Appearances |
|---|------------|:---:|:---:|:---:|
| 1 | $\langle \texttt{outer while}, \sigma_0 \rangle \to \sigma_2$ | No | Yes | 1 |
| 2 | $\langle \texttt{inner while}, \sigma_0 \rangle \to \sigma_2$ | No | Yes | 1 |
| 3 | $\langle x := x - 2 \texttt{;} \ y := y + 3, \sigma_0 \rangle \to \sigma_2$ | No | Yes | 1 |
| 4 | $\langle x := x - 2, \sigma_0 \rangle \to \sigma_1$ | No | No | 0 |
| 5 | $\langle y := y + 3, \sigma_1 \rangle \to \sigma_2$ | No | Yes | 1 |
| 6 | $\langle \texttt{inner while}, \sigma_2 \rangle \to \sigma_2$ | Yes | Yes | **2** |
| 7 | $\langle \texttt{outer while}, \sigma_2 \rangle \to \sigma_2$ | Yes | Yes | **2** |

**Total: 1 + 1 + 1 + 0 + 1 + 2 + 2 = 8**

### Explanation of the 2 appearances in transitions 6 and 7

Transitions 6 and 7 use the $\text{WhF}_{\text{NS}}$ rule:

$$\frac{}{\langle \texttt{while } b \texttt{ do } s \texttt{ end}, \sigma_2 \rangle \to \sigma_2} \ (\text{WhF}_{\text{NS}})$$

When the condition is false, the while-loop state remains unchanged, so $\sigma_2$ appears on **both** the left and right sides of the transition. Per the problem statement, this counts as 2 appearances.

### Conclusion

The state $\sigma_{\text{zero}}[x \mapsto -1][y \mapsto 3]$ appears exactly **8 times** in the derivation tree: 5 times on the right side of transitions and 3 times on the left side of transitions.
