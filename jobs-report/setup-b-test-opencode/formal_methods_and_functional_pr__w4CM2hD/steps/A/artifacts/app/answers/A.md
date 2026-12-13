# Answer to Question A: Count of $\text{WhF}_{\text{NS}}$ Applications

## Step 1: Initial State

We start from the state $\sigma_{\text{zero}}$ with $x \mapsto 1$. By definition of $\sigma_{\text{zero}}$, we have $\sigma_{\text{zero}}(y) = 0$ for all variables $y$. Thus:

$$\sigma_0 = \{x \mapsto 1,\ y \mapsto 0\}$$

## Step 2: Tracing the Program Execution

The program is:

$$s \equiv \texttt{while } y = 0 \texttt{ do } \bigl(\texttt{while } x > 0 \texttt{ do } (x := x - 2;\ y := y + 3)\texttt{ end}\bigr) \texttt{ end}$$

### Outer while — first check (condition $\mathcal{B}[[y = 0]]\sigma_0$)

Since $\sigma_0(y) = 0$, we have $\mathcal{B}[[y = 0]]\sigma_0 = \text{tt}$. We apply the **$\text{WhT}_{\text{NS}}$** rule. We must now evaluate the body — the inner while loop — from state $\sigma_0$.

### Inner while — first check (condition $\mathcal{B}[[x > 0]]\sigma_0$)

Since $\sigma_0(x) = 1 > 0$, we have $\mathcal{B}[[x > 0]]\sigma_0 = \text{tt}$. We apply **$\text{WhT}_{\text{NS}}$** for the inner while. We must evaluate the sequence $x := x - 2;\ y := y + 3$ from state $\sigma_0$.

#### Assignment $x := x - 2$

$$\mathcal{A}[[x - 2]]\sigma_0 = \mathcal{A}[[x]]\sigma_0 - 2 = 1 - 2 = -1$$

By **$\text{Ass}_{\text{NS}}$**:

$$\sigma_1 = \sigma_0[x \mapsto -1] = \{x \mapsto -1,\ y \mapsto 0\}$$

#### Assignment $y := y + 3$

$$\mathcal{A}[[y + 3]]\sigma_1 = \mathcal{A}[[y]]\sigma_1 + 3 = 0 + 3 = 3$$

By **$\text{Ass}_{\text{NS}}$**:

$$\sigma_2 = \sigma_1[y \mapsto 3] = \{x \mapsto -1,\ y \mapsto 3\}$$

By **$\text{Seq}_{\text{NS}}$**:

$$\langle x := x - 2;\ y := y + 3,\ \sigma_0 \rangle \to \sigma_2$$

### Inner while — second check (condition $\mathcal{B}[[x > 0]]\sigma_2$)

Since $\sigma_2(x) = -1 \ngtr 0$, we have $\mathcal{B}[[x > 0]]\sigma_2 = \text{ff}$. We apply **$\text{WhF}_{\text{NS}}$**:

$$\frac{}{\langle \texttt{while } x > 0 \texttt{ do } (x := x - 2;\ y := y + 3)\texttt{ end},\ \sigma_2 \rangle \to \sigma_2}\ \ \ \text{(WhF}_{\text{NS}}\text{)}$$

**This is the first application of $\text{WhF}_{\text{NS}}$.**

Thus the inner while loop terminates in state $\sigma_2$.

### Outer while — second check (condition $\mathcal{B}[[y = 0]]\sigma_2$)

Since $\sigma_2(y) = 3 \neq 0$, we have $\mathcal{B}[[y = 0]]\sigma_2 = \text{ff}$. We apply **$\text{WhF}_{\text{NS}}$**:

$$\frac{}{\langle \texttt{while } y = 0 \texttt{ do } (\texttt{while } x > 0 \texttt{ do } \dots\texttt{ end}),\ \sigma_2 \rangle \to \sigma_2}\ \ \ \text{(WhF}_{\text{NS}}\text{)}$$

**This is the second application of $\text{WhF}_{\text{NS}}$.**

Thus the outer while loop terminates, and the entire program yields:

$$\langle s,\ \sigma_0 \rangle \to \sigma_2 = \{x \mapsto -1,\ y \mapsto 3\}$$

## Step 3: Counting $\text{WhF}_{\text{NS}}$ Applications

The $\text{WhF}_{\text{NS}}$ rule is applied exactly when the guard of a while-loop evaluates to false. There are two while-loops in the program:

1. **Inner while** (`while $x > 0$ do … end`): Guard evaluated twice, second evaluation yields false (state $\sigma_2$ where $x = -1$). $\Rightarrow$ **1 application.**
2. **Outer while** (`while $y = 0$ do … end`): Guard evaluated twice, second evaluation yields false (state $\sigma_2$ where $y = 3$). $\Rightarrow$ **1 application.**

## Answer

$$\boxed{2}$$

The rule $\text{WhF}_{\text{NS}}$ is applied exactly **2 times** in the derivation tree.
