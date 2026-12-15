# Solution: Count of WhF_NS Applications

## Initial State

The initial state is $\sigma_0 = \sigma_{\text{zero}}[x \mapsto 1]$, where $\sigma_{\text{zero}}(v) = 0$ for every variable $v$. Thus:

$$\sigma_0(x) = 1, \quad \sigma_0(y) = 0, \quad \sigma_0(v) = 0 \text{ for all } v \neq x,y.$$

## Statement to Execute

$$S \equiv \texttt{while } y = 0 \texttt{ do } W \texttt{ end}$$

where $W$ is the inner loop:

$$W \equiv \texttt{while } x > 0 \texttt{ do } (x := x - 2 \texttt{;} \ y := y + 3) \texttt{ end}.$$

## Derivation (Step by Step)

We derive $\langle S, \sigma_0 \rangle \to \sigma_{\text{final}}$ using the rules of natural semantics.

---

### Iteration 1 of the outer `while y = 0` loop

We first check the outer loop's condition under $\sigma_0$:

$$\mathcal{B}[[y = 0]]\sigma_0 = \mathcal{B}[[y]]\sigma_0 \text{ (= } 0 \text{) } = \mathcal{B}[[0]]\sigma_0 \text{ (= } 0 \text{)} = tt.$$

Since the condition evaluates to $tt$, we apply the **$\text{WhT}_{\text{NS}}$** rule. We must execute the body $W$ starting from $\sigma_0$ and then attempt the outer loop again.

---

### Execution of the inner `while x > 0` loop (body $W$)

#### Iteration 1 of the inner loop

Check condition under $\sigma_0$:

$$\mathcal{B}[[x > 0]]\sigma_0 = 1 > 0 = tt.$$

Condition is $tt$, so we apply **$\text{WhT}_{\text{NS}}$** and execute the body $B = (x := x - 2 \texttt{;} \ y := y + 3)$.

**Executing $B = (x := x - 2 \texttt{;} \ y := y + 3)$ under $\sigma_0$:**

- *First assignment* $x := x - 2$:
  $$\mathcal{A}[[x - 2]]\sigma_0 = \sigma_0(x) - 2 = 1 - 2 = -1.$$
  By $\text{Ass}_{\text{NS}}$:
  $$\langle x := x - 2, \sigma_0 \rangle \to \sigma_0[x \mapsto -1].$$
  Let $\sigma_{1a} = \sigma_0[x \mapsto -1]$, so $\sigma_{1a}(x) = -1$ and $\sigma_{1a}(y) = 0$.

- *Second assignment* $y := y + 3$:
  $$\mathcal{A}[[y + 3]]\sigma_{1a} = \sigma_{1a}(y) + 3 = 0 + 3 = 3.$$
  By $\text{Ass}_{\text{NS}}$:
  $$\langle y := y + 3, \sigma_{1a} \rangle \to \sigma_{1a}[y \mapsto 3].$$
  Let $\sigma_1 = \sigma_{1a}[y \mapsto 3]$, so $\sigma_1(x) = -1$ and $\sigma_1(y) = 3$.

- By $\text{Seq}_{\text{NS}}$:
  $$\langle x := x - 2 \texttt{;} \ y := y + 3, \sigma_0 \rangle \to \sigma_1.$$

#### Iteration 2 of the inner loop — **termination**

Now check the inner loop condition under $\sigma_1$:

$$\mathcal{B}[[x > 0]]\sigma_1 = -1 > 0 = ff.$$

Condition is $ff$, so we apply **$\text{WhF}_{\text{NS}}$**:

$$\frac{}{\langle \texttt{while } x > 0 \texttt{ do } B \texttt{ end}, \sigma_1 \rangle \to \sigma_1} \ (\text{WhF}_{\text{NS}})$$

This is the **first** application of $\text{WhF}_{\text{NS}}$.

By transitivity from the $\text{WhT}_{\text{NS}}$ that entered the inner loop, we have:

$$\langle W, \sigma_0 \rangle \to \sigma_1.$$

---

### Back to the outer `while y = 0` loop — check after body execution

After executing the body $W$, we reach state $\sigma_1$ where $\sigma_1(x) = -1$ and $\sigma_1(y) = 3$. Now we re-enter the outer loop from $\sigma_1$:

$$\mathcal{B}[[y = 0]]\sigma_1 = 3 = 0 = ff.$$

Condition is $ff$, so we apply **$\text{WhF}_{\text{NS}}$**:

$$\frac{}{\langle \texttt{while } y = 0 \texttt{ do } W \texttt{ end}, \sigma_1 \rangle \to \sigma_1} \ (\text{WhF}_{\text{NS}})$$

This is the **second** application of $\text{WhF}_{\text{NS}}$.

---

## Summary of $\text{WhF}_{\text{NS}}$ Applications

The $\text{WhF}_{\text{NS}}$ rule is applied exactly **2** times in the derivation tree:

1. **Once** for the **inner** loop `while x > 0 do ... end`, when it terminates because $x = -1$ (not $> 0$) after the first iteration.

2. **Once** for the **outer** loop `while y = 0 do ... end`, when it terminates because $y = 3$ (not equal to $0$) after the body executes once.

## Answer

$\boxed{2}$
