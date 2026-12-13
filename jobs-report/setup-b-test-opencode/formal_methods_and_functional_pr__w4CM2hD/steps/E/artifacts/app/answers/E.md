# Answer to Question E: Count of Appearances of $\sigma_{\text{zero}}[x \mapsto 1]$

## Notation

Let $\sigma_0 = \sigma_{\text{zero}}[x \mapsto 1]$. By definition:
$$\sigma_0 = \{x \mapsto 1,\ y \mapsto 0\}$$

We also define the intermediate states reached during execution:
$$\sigma_1 = \sigma_0[x \mapsto -1] = \{x \mapsto -1,\ y \mapsto 0\}$$
$$\sigma_2 = \sigma_1[y \mapsto 3] = \{x \mapsto -1,\ y \mapsto 3\}$$

The question asks how many times $\sigma_0$ appears on **both sides** of any transition $\langle s, \sigma \rangle \to \sigma'$ in the derivation tree.

## Full Derivation Tree

Below I list every judgment (transition) in the derivation tree, with its inference rule, and mark which ones contain $\sigma_0$.

### 1. Root judgment (the goal itself)

$$\frac{
  \frac{
    \frac{
      \frac{}{\langle \texttt{skip}, \sigma \rangle \to \sigma}\ (\text{Skip}_{\text{NS}})
      \quad \dots
    }{\langle x := x - 2,\ \sigma_0 \rangle \to \sigma_1}\ (\text{Ass}_{\text{NS}})
    \quad
    \frac{}{\langle y := y + 3,\ \sigma_1 \rangle \to \sigma_2}\ (\text{Ass}_{\text{NS}})
  }{\langle x := x - 2;\ y := y + 3,\ \sigma_0 \rangle \to \sigma_2}\ (\text{Seq}_{\text{NS}})
  \quad
  \frac{}{\langle \texttt{inner-while},\ \sigma_2 \rangle \to \sigma_2}\ (\text{WhF}_{\text{NS}})
}{\langle \texttt{inner-while},\ \sigma_0 \rangle \to \sigma_2}\ (\text{WhT}_{\text{NS}})
\quad
\frac{}{\langle \texttt{outer-while},\ \sigma_2 \rangle \to \sigma_2}\ (\text{WhF}_{\text{NS}})
}{\langle \texttt{outer-while},\ \sigma_0 \rangle \to \sigma_2}\ (\text{WhT}_{\text{NS}})$$

### Explicit list of all judgments containing $\sigma_0$

We list only the judgments where $\sigma_0$ appears (on the left or right of a $\to$):

| # | Judgment | Side | Reason |
|---|----------|------|--------|
| 1 | $\langle x := x - 2,\ \boldsymbol{\sigma_0} \rangle \to \sigma_1$ | Left | $\text{Ass}_{\text{NS}}$ premise of the sequence |
| 2 | $\langle x := x - 2;\ y := y + 3,\ \boldsymbol{\sigma_0} \rangle \to \sigma_2$ | Left | $\text{Seq}_{\text{NS}}$ conclusion (left side) |
| 3 | $\langle \texttt{inner-while},\ \boldsymbol{\sigma_0} \rangle \to \sigma_2$ | Left | $\text{WhT}_{\text{NS}}$ premise (outer while's body evaluates from $\sigma_0$) |
| 4 | $\langle \texttt{outer-while},\ \boldsymbol{\sigma_0} \rangle \to \sigma_2$ | Left | Root judgment ($\text{WhT}_{\text{NS}}$ conclusion) |

### Checking the right side

No transition in the derivation tree has $\sigma_0$ as its output state:
- The assignment $x := x - 2$ outputs $\sigma_1 \neq \sigma_0$.
- The assignment $y := y + 3$ outputs $\sigma_2 \neq \sigma_0$.
- The sequence outputs $\sigma_2 \neq \sigma_0$.
- The inner while outputs $\sigma_2 \neq \sigma_0$.
- The outer while outputs $\sigma_2 \neq \sigma_0$.

So $\sigma_0$ appears **0 times on the right side**.

## Answer

$$\boxed{4}$$

The state $\sigma_{\text{zero}}[x \mapsto 1]$ appears exactly **4 times** in the derivation tree — all on the left side (input state), and never on the right side.
