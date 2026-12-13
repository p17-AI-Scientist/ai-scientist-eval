# Answer to Question B: Count of $\text{WhT}_{\text{NS}}$ Applications

## Execution Trace

We start from the state $\sigma_0 = \{x \mapsto 1,\ y \mapsto 0\}$.

### Iteration 1 — Outer while guard: true

$$\mathcal{B}[[y = 0]]\sigma_0 = \text{tt}$$

Apply **$\text{WhT}_{\text{NS}}$** for the outer while loop. This is the **first application** of $\text{WhT}_{\text{NS}}$.

We must evaluate the body (the inner while loop) from $\sigma_0$.

### Iteration 1 — Inner while guard: true

$$\mathcal{B}[[x > 0]]\sigma_0 = \text{tt}$$

Apply **$\text{WhT}_{\text{NS}}$** for the inner while loop. This is the **second application** of $\text{WhT}_{\text{NS}}$.

We evaluate the sequence $x := x - 2;\ y := y + 3$ from $\sigma_0$:

- $\langle x := x - 2,\ \sigma_0 \rangle \to \sigma_1 = \{x \mapsto -1,\ y \mapsto 0\}$ ($\mathcal{A}[[x - 2]]\sigma_0 = 1 - 2 = -1$)
- $\langle y := y + 3,\ \sigma_1 \rangle \to \sigma_2 = \{x \mapsto -1,\ y \mapsto 3\}$ ($\mathcal{A}[[y + 3]]\sigma_1 = 0 + 3 = 3$)

By $\text{Seq}_{\text{NS}}$: $\langle x := x - 2;\ y := y + 3,\ \sigma_0 \rangle \to \sigma_2$.

### Inner while guard (second check): false

$$\mathcal{B}[[x > 0]]\sigma_2 = \mathcal{B}[[x > 0]](\{x \mapsto -1,\ y \mapsto 3\}) = \text{ff}$$

Apply **$\text{WhF}_{\text{NS}}$** for the inner while loop. The inner loop terminates, returning state $\sigma_2$.

### Outer while guard (second check): false

$$\mathcal{B}[[y = 0]]\sigma_2 = \mathcal{B}[[y = 0]](\{x \mapsto -1,\ y \mapsto 3\}) = \text{ff}$$

Apply **$\text{WhF}_{\text{NS}}$** for the outer while loop. The outer loop terminates, returning state $\sigma_2$.

## Counting $\text{WhT}_{\text{NS}}$ Applications

The $\text{WhT}_{\text{NS}}$ rule fires exactly once per loop iteration in which the guard evaluates to **true**.

1. **Outer while**: guard true exactly once (at $\sigma_0$, since $\sigma_0(y) = 0$). After one iteration the guard becomes false ($\sigma_2(y) = 3$). $\Rightarrow$ **1 application.**
2. **Inner while**: guard true exactly once (at $\sigma_0$, since $\sigma_0(x) = 1 > 0$). After one iteration the guard becomes false ($\sigma_2(x) = -1$). $\Rightarrow$ **1 application.**

## Answer

$$\boxed{2}$$

The rule $\text{WhT}_{\text{NS}}$ is applied exactly **2 times** in the derivation tree.
