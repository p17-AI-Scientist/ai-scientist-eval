# Answer to Question D: Count of $\text{Ass}_{\text{NS}}$ Applications

## Background

The $\text{Ass}_{\text{NS}}$ rule:

$$\frac{}{\langle x \texttt{ := } e, \sigma \rangle \to \sigma[x \mapsto \mathcal{A}[[e]]\sigma]}\ \ \ (\text{Ass}_{\text{NS}})$$

is applied once for each assignment statement $x := e$ that is executed during the derivation.

## Syntactic Analysis

The program is:

$$\texttt{while } y = 0 \texttt{ do } \bigl(\texttt{while } x > 0 \texttt{ do } (x := x - 2;\ y := y + 3)\texttt{ end}\bigr) \texttt{ end}$$

There are **exactly two** assignment statements in the entire program:

1. $x := x - 2$
2. $y := y + 3$

Both appear as sequential components of the body of the inner while loop.

## Execution Trace

We start from $\sigma_0 = \{x \mapsto 1,\ y \mapsto 0\}$.

1. **Outer while** at $\sigma_0$: guard $y = 0$ is **true** → enter body.
2. **Inner while** at $\sigma_0$: guard $x > 0$ is **true** → enter body.
3. Evaluate $x := x - 2$ from $\sigma_0$:
   - $\mathcal{A}[[x - 2]]\sigma_0 = 1 - 2 = -1$.
   - By $\text{Ass}_{\text{NS}}$: $\langle x := x - 2,\ \sigma_0 \rangle \to \sigma_1 = \{x \mapsto -1,\ y \mapsto 0\}$.
   - **This is the 1st application of $\text{Ass}_{\text{NS}}$.**
4. Evaluate $y := y + 3$ from $\sigma_1$:
   - $\mathcal{A}[[y + 3]]\sigma_1 = 0 + 3 = 3$.
   - By $\text{Ass}_{\text{NS}}$: $\langle y := y + 3,\ \sigma_1 \rangle \to \sigma_2 = \{x \mapsto -1,\ y \mapsto 3\}$.
   - **This is the 2nd application of $\text{Ass}_{\text{NS}}$.**
5. **Inner while** at $\sigma_2$: guard $x > 0$ is **false** → exit.
6. **Outer while** at $\sigma_2$: guard $y = 0$ is **false** → exit.

Each assignment appears exactly once in the program text and the loop body executes exactly once, so each assignment fires $\text{Ass}_{\text{NS}}$ exactly once.

## Answer

$$\boxed{2}$$

The rule $\text{Ass}_{\text{NS}}$ is applied exactly **2 times** in the derivation tree.
