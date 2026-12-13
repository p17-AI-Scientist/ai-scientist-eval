# Answer to Question C: Count of $\text{Seq}_{\text{NS}}$ Applications

## Background

The $\text{Seq}_{\text{NS}}$ rule:

$$\frac{\langle s_1, \sigma \rangle \to \sigma' \quad \langle s_2, \sigma' \rangle \to \sigma''}{\langle s_1 \texttt{;} s_2, \sigma \rangle \to \sigma''}\ \ \ (\text{Seq}_{\text{NS}})$$

is applied once for every syntactic sequence construct $s_1; s_2$ that is evaluated during the derivation.

## Syntactic Analysis

The program is:

$$\texttt{while } y = 0 \texttt{ do } \bigl(\texttt{while } x > 0 \texttt{ do } (x := x - 2;\ y := y + 3)\texttt{ end}\bigr) \texttt{ end}$$

There is **exactly one** sequence construct in the entire program: the body of the inner while loop, namely:

$$x := x - 2;\ y := y + 3$$

## Execution Trace (summary)

We start from $\sigma_0 = \{x \mapsto 1,\ y \mapsto 0\}$.

1. **Outer while**: guard $y = 0$ is **true** at $\sigma_0$. Enter body.
2. **Inner while**: guard $x > 0$ is **true** at $\sigma_0$. Enter body.
3. Evaluate the sequence $x := x - 2;\ y := y + 3$ from $\sigma_0$.
   - $x := x - 2$ yields $\sigma_1 = \{x \mapsto -1,\ y \mapsto 0\}$.
   - $y := y + 3$ yields $\sigma_2 = \{x \mapsto -1,\ y \mapsto 3\}$.
   - By $\text{Seq}_{\text{NS}}$: $\langle x := x - 2;\ y := y + 3,\ \sigma_0 \rangle \to \sigma_2$.
4. **Inner while** (second check): guard $x > 0$ is **false** at $\sigma_2$. Exit.
5. **Outer while** (second check): guard $y = 0$ is **false** at $\sigma_2$. Exit.

## Counting

The sequence construct appears exactly once syntactically, and its single evaluation fires $\text{Seq}_{\text{NS}}$ exactly once.

## Answer

$$\boxed{1}$$

The rule $\text{Seq}_{\text{NS}}$ is applied exactly **1 time** in the derivation tree.
