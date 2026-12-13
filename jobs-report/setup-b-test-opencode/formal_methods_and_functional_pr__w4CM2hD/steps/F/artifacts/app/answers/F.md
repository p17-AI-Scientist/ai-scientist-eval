# Answer to Question F: Count of Appearances of $\sigma_{\text{zero}}[x \mapsto -1]$

## Notation

Let $\sigma_1 = \sigma_{\text{zero}}[x \mapsto -1]$. By definition:
$$\sigma_1 = \{x \mapsto -1,\ y \mapsto 0\}$$

This is the state reached immediately after executing $x := x - 2$ from $\sigma_0 = \{x \mapsto 1,\ y \mapsto 0\}$.

## Full Derivation Tree (relevant portion)

The $\text{Seq}_{\text{NS}}$ rule for the sequence $x := x - 2;\ y := y + 3$ reads:

$$\frac{
  \frac{}{\langle x := x - 2,\ \sigma_0 \rangle \to \sigma_1}\ (\text{Ass}_{\text{NS}})
  \quad
  \frac{}{\langle y := y + 3,\ \sigma_1 \rangle \to \sigma_2}\ (\text{Ass}_{\text{NS}})
}{\langle x := x - 2;\ y := y + 3,\ \sigma_0 \rangle \to \sigma_2}\ (\text{Seq}_{\text{NS}})$$

where $\sigma_0 = \{x \mapsto 1,\ y \mapsto 0\}$ and $\sigma_2 = \{x \mapsto -1,\ y \mapsto 3\}$.

## Explicit list of all judgments containing $\sigma_1$

| # | Judgment | Side | Rule |
|---|----------|------|------|
| 1 | $\langle x := x - 2,\ \sigma_0 \rangle \to \boldsymbol{\sigma_1}$ | Right | $\text{Ass}_{\text{NS}}$ |
| 2 | $\langle y := y + 3,\ \boldsymbol{\sigma_1} \rangle \to \sigma_2$ | Left | $\text{Ass}_{\text{NS}}$ |

## Checking for other occurrences

- The $\text{Seq}_{\text{NS}}$ conclusion has input $\sigma_0$ and output $\sigma_2$, neither of which is $\sigma_1$.
- The outer $\text{WhT}_{\text{NS}}$ has input $\sigma_0$ and outputs the result of the inner while.
- The inner $\text{WhT}_{\text{NS}}$ has input $\sigma_0$ and outputs $\sigma_2$.
- The inner $\text{WhF}_{\text{NS}}$ has input $\sigma_2$ and outputs $\sigma_2$.
- The outer $\text{WhF}_{\text{NS}}$ has input $\sigma_2$ and outputs $\sigma_2$.

None of these involve $\sigma_1$.

## Answer

$$\boxed{2}$$

The state $\sigma_{\text{zero}}[x \mapsto -1]$ appears exactly **2 times** in the derivation tree — once as the output of the assignment $x := x - 2$, and once as the input to the assignment $y := y + 3$.
