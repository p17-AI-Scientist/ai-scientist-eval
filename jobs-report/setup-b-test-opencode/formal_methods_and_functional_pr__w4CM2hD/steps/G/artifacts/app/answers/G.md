# Answer to Question G: Count of Appearances of $\sigma_{\text{zero}}[x \mapsto -1][y \mapsto 3]$

## Notation

Let $\sigma_2 = \sigma_{\text{zero}}[x \mapsto -1][y \mapsto 3]$. By definition:
$$\sigma_2 = \{x \mapsto -1,\ y \mapsto 3\}$$

This is the final state reached after all assignments execute in the inner while loop body.

## Full Derivation Tree (all judgments)

Below is the complete derivation tree. I mark every judgment that contains $\sigma_2$ and indicate which side(s).

### The sequence (inner body of inner while)

$$\frac{
  \frac{}{\langle x := x - 2,\ \sigma_0 \rangle \to \sigma_1}\ (\text{Ass}_{\text{NS}})
  \quad
  \frac{}{\langle y := y + 3,\ \boldsymbol{\sigma_1} \rangle \to \boldsymbol{\sigma_2}}\ (\text{Ass}_{\text{NS}})
}{\langle x := x - 2;\ y := y + 3,\ \sigma_0 \rangle \to \boldsymbol{\sigma_2}}\ (\text{Seq}_{\text{NS}})$$

**$\sigma_2$ on right side only.** → **1 appearance.**

### Inner while loop

$$\frac{
  \frac{}{\langle x := x - 2;\ y := y + 3,\ \sigma_0 \rangle \to \boldsymbol{\sigma_2}}
  \quad
  \frac{}{\langle \texttt{inner-while},\ \boldsymbol{\sigma_2} \rangle \to \boldsymbol{\sigma_2}}\ (\text{WhF}_{\text{NS}})
}{\langle \texttt{inner-while},\ \sigma_0 \rangle \to \boldsymbol{\sigma_2}}\ (\text{WhT}_{\text{NS}})$$

- Premise (inner while guard false at $\sigma_2$):
  $\langle \texttt{inner-while},\ \boldsymbol{\sigma_2} \rangle \to \boldsymbol{\sigma_2}$ — **both sides**. → **2 appearances.**

- Conclusion: $\langle \texttt{inner-while},\ \sigma_0 \rangle \to \boldsymbol{\sigma_2}$ — **right side only**. → **1 appearance.**

(Note: the judgment $\langle x := x - 2;\ y := y + 3,\ \sigma_0 \rangle \to \sigma_2$ was already counted above.)

### Outer while loop

$$\frac{
  \frac{}{\langle \texttt{inner-while},\ \sigma_0 \rangle \to \boldsymbol{\sigma_2}}
  \quad
  \frac{}{\langle \texttt{outer-while},\ \boldsymbol{\sigma_2} \rangle \to \boldsymbol{\sigma_2}}\ (\text{WhF}_{\text{NS}})
}{\langle \texttt{outer-while},\ \sigma_0 \rangle \to \boldsymbol{\sigma_2}}\ (\text{WhT}_{\text{NS}})$$

- Premise (outer while guard false at $\sigma_2$):
  $\langle \texttt{outer-while},\ \boldsymbol{\sigma_2} \rangle \to \boldsymbol{\sigma_2}$ — **both sides**. → **2 appearances.**

- Conclusion (root): $\langle \texttt{outer-while},\ \sigma_0 \rangle \to \boldsymbol{\sigma_2}$ — **right side only**. → **1 appearance.**

(Note: the judgment $\langle \texttt{inner-while},\ \sigma_0 \rangle \to \sigma_2$ was already counted above.)

## Summary Table

| # | Judgment | Side of $\sigma_2$ | Count |
|---|----------|---------------------|-------|
| 1 | $\langle y := y + 3,\ \sigma_1 \rangle \to \boldsymbol{\sigma_2}$ | Right (Ass_NS) | 1 |
| 2 | $\langle x := x - 2;\ y := y + 3,\ \sigma_0 \rangle \to \boldsymbol{\sigma_2}$ | Right (Seq_NS) | 1 |
| 3 | $\langle \texttt{inner-while},\ \boldsymbol{\sigma_2} \rangle \to \boldsymbol{\sigma_2}$ | Left + Right (WhF_NS) | 2 |
| 4 | $\langle \texttt{inner-while},\ \sigma_0 \rangle \to \boldsymbol{\sigma_2}$ | Right (WhT_NS) | 1 |
| 5 | $\langle \texttt{outer-while},\ \boldsymbol{\sigma_2} \rangle \to \boldsymbol{\sigma_2}$ | Left + Right (WhF_NS) | 2 |
| 6 | $\langle \texttt{outer-while},\ \sigma_0 \rangle \to \boldsymbol{\sigma_2}$ | Right (WhT_NS, root) | 1 |
| **Total** | | | **8** |

## Answer

$$\boxed{8}$$

The state $\sigma_{\text{zero}}[x \mapsto -1][y \mapsto 3]$ appears exactly **8 times** in the derivation tree.
