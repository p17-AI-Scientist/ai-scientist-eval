# Question A — Count of $\text{WhF}_{\text{NS}}$ applications

## Statement of the problem

We are asked to determine how many times the rule $\text{WhF}_{\text{NS}}$ is applied in the derivation tree for

$$\langle\; \texttt{while } y = 0 \texttt{ do }(\texttt{while } x > 0 \texttt{ do }(x := x - 2;\; y := y + 3))\texttt{ end},\; \sigma_0\;\rangle \to \sigma_f$$

where $\sigma_0 = \sigma_{\text{zero}}$ with $\sigma_0(x) = 1$ and $\sigma_0(y) = 0$.

## Solution

We trace the big-step derivation from the top level down.

### Step 0 — Outer while, first check

$\sigma_0 = \{x \mapsto 1,\; y \mapsto 0\}$.

Evaluate guard: $\mathcal{B}[\![\,y = 0\,]\!]\sigma_0$. Since $\mathcal{A}[\![\,y\,]\!]\sigma_0 = \sigma_0(y) = 0$, the condition $0 = 0$ holds, so the boolean evaluates to **true**.

By rule $\text{WhT}_{\text{NS}}$ we must execute the body and re-enter the outer while:

$$\frac{
  \langle\texttt{body},\; \sigma_0\rangle \to \sigma_1
  \qquad
  \langle\texttt{while } y = 0 \texttt{ do body end},\; \sigma_1\rangle \to \sigma_f
}{
  \langle\texttt{while } y = 0 \texttt{ do body end},\; \sigma_0\rangle \to \sigma_f
}(\text{WhT}_{\text{NS}})$$

where $\text{body} \equiv \texttt{while } x > 0 \texttt{ do }(x := x - 2;\; y := y + 3)\texttt{ end}$.

### Step 1 — Inner while, first check (from $\sigma_0$)

$\sigma_0(x) = 1 > 0$, so the inner guard $x > 0$ is **true**.

By $\text{WhT}_{\text{NS}}$:

$$\frac{
  \langle x := x - 2;\; y := y + 3,\; \sigma_0\rangle \to \sigma_a
  \qquad
  \langle\texttt{while } x > 0 \texttt{ do }(x := x - 2;\; y := y + 3)\texttt{ end},\; \sigma_a\rangle \to \sigma_1
}{
  \langle\texttt{while } x > 0 \texttt{ do }(x := x - 2;\; y := y + 3)\texttt{ end},\; \sigma_0\rangle \to \sigma_1
}(\text{WhT}_{\text{NS}})$$

### Step 2 — Body execution (from $\sigma_0$)

By $\text{Seq}_{\text{NS}}$:

$$\frac{
  \langle x := x - 2,\; \sigma_0\rangle \to \sigma_0'
  \qquad
  \langle y := y + 3,\; \sigma_0'\rangle \to \sigma_a
}{
  \langle x := x - 2;\; y := y + 3,\; \sigma_0\rangle \to \sigma_a
}(\text{Seq}_{\text{NS}})$$

- Assignment 1: $\mathcal{A}[\![\,x - 2\,]\!]\sigma_0 = \sigma_0(x) - 2 = 1 - 2 = -1$, so $\sigma_0' = \sigma_0[x \mapsto -1] = \{x \mapsto -1,\; y \mapsto 0\}$. (1st $\text{Ass}_{\text{NS}}$)
- Assignment 2: $\mathcal{A}[\![\,y + 3\,]\!]\sigma_0' = \sigma_0'(y) + 3 = 0 + 3 = 3$, so $\sigma_a = \sigma_0'[y \mapsto 3] = \{x \mapsto -1,\; y \mapsto 3\}$. (2nd $\text{Ass}_{\text{NS}}$)

Thus $\sigma_a = \{x \mapsto -1,\; y \mapsto 3\}$, which is also $\sigma_1$.

### Step 3 — Inner while, second check (from $\sigma_1 = \{x \mapsto -1,\; y \mapsto 3\}$)

Evaluate guard: $\mathcal{A}[\![\,x\,]\!]\sigma_1 = -1$. Since $-1 \ngtr 0$, the boolean evaluates to **false**.

By rule $\text{WhF}_{\text{NS}}$:

$$\langle\texttt{while } x > 0 \texttt{ do }(x := x - 2;\; y := y + 3)\texttt{ end},\; \sigma_1\rangle \to \sigma_1 \quad (\text{WhF}_{\text{NS}})$$

**This is the 1st application of $\text{WhF}_{\text{NS}}$.**

The inner while terminates immediately with $\sigma_1 = \{x \mapsto -1,\; y \mapsto 3\}$.

### Step 4 — Outer while, second check (from $\sigma_1 = \{x \mapsto -1,\; y \mapsto 3\}$)

We now need to evaluate $\langle\texttt{while } y = 0 \texttt{ do body end},\; \sigma_1\rangle \to \sigma_f$.

Evaluate guard: $\mathcal{A}[\![\,y\,]\!]\sigma_1 = \sigma_1(y) = 3$. Since $3 \neq 0$, the boolean evaluates to **false**.

By rule $\text{WhF}_{\text{NS}}$:

$$\langle\texttt{while } y = 0 \texttt{ do body end},\; \sigma_1\rangle \to \sigma_1 \quad (\text{WhF}_{\text{NS}})$$

**This is the 2nd application of $\text{WhF}_{\text{NS}}$.**

### Conclusion

The final state is $\sigma_f = \{x \mapsto -1,\; y \mapsto 3\}$.

The derivation tree applies the rule $\text{WhF}_{\text{NS}}$ exactly **2 times**:

1. Once for the **inner** $\texttt{while } x > 0$ loop (when $x = -1 \ngtr 0$).
2. Once for the **outer** $\texttt{while } y = 0$ loop (when $y = 3 \neq 0$).

**Answer: 2**
