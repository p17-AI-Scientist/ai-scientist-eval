# Solution: Count of $\text{WhT}_{\text{NS}}$ Applications

## Initial State

The initial state is $\sigma_0 = \sigma_{\text{zero}}[x \mapsto 1]$, where $\sigma_{\text{zero}}(v) = 0$ for every variable $v$. Thus:

$$\sigma_0(x) = 1, \quad \sigma_0(y) = 0, \quad \sigma_0(v) = 0 \text{ for all } v \neq x, y.$$

## Statement to Execute

$$S \equiv \texttt{while } y = 0 \texttt{ do } W \texttt{ end}$$

where $W$ is the inner loop:

$$W \equiv \texttt{while } x > 0 \texttt{ do } (x := x - 2 \texttt{;} \ y := y + 3) \texttt{ end}.$$

## Derivation (Step by Step)

We derive $\langle S, \sigma_0 \rangle \to \sigma_{\text{final}}$ using the rules of natural semantics.

---

### Step 1: Enter the outer `while y = 0` loop — **1st application of $\text{WhT}_{\text{NS}}$**

We check the outer loop's condition under $\sigma_0$:

$$\mathcal{B}[[y = 0]]\sigma_0 = 0 = 0 = tt.$$

Since the condition evaluates to $tt$, we apply the **$\text{WhT}_{\text{NS}}$** rule. This is the **first application** of $\text{WhT}_{\text{NS}}$.

We must execute the body $W$ starting from $\sigma_0$ and then re-enter the outer loop from the resulting state.

---

### Step 2: Execute the inner `while x > 0` loop (body $W$)

#### Step 2a: Enter the inner loop — **2nd application of $\text{WhT}_{\text{NS}}$**

Check the inner loop's condition under $\sigma_0$:

$$\mathcal{B}[[x > 0]]\sigma_0 = 1 > 0 = tt.$$

Since the condition evaluates to $tt$, we apply the **$\text{WhT}_{\text{NS}}$** rule. This is the **second application** of $\text{WhT}_{\text{NS}}$.

We must execute the body $B = (x := x - 2 \texttt{;} \ y := y + 3)$ starting from $\sigma_0$, then re-enter the inner loop.

#### Step 2b: Execute the body $B$

- **First assignment** $x := x - 2$:
  $$\mathcal{A}[[x - 2]]\sigma_0 = \sigma_0(x) - 2 = 1 - 2 = -1.$$
  By $\text{Ass}_{\text{NS}}$:
  $$\langle x := x - 2, \sigma_0 \rangle \to \sigma_{1a}, \quad \text{where } \sigma_{1a} = \sigma_0[x \mapsto -1].$$
  So $\sigma_{1a}(x) = -1$ and $\sigma_{1a}(y) = 0$.

- **Second assignment** $y := y + 3$:
  $$\mathcal{A}[[y + 3]]\sigma_{1a} = \sigma_{1a}(y) + 3 = 0 + 3 = 3.$$
  By $\text{Ass}_{\text{NS}}$:
  $$\langle y := y + 3, \sigma_{1a} \rangle \to \sigma_1, \quad \text{where } \sigma_1 = \sigma_{1a}[y \mapsto 3].$$
  So $\sigma_1(x) = -1$ and $\sigma_1(y) = 3$.

- By $\text{Seq}_{\text{NS}}$:
  $$\langle B, \sigma_0 \rangle \to \sigma_1.$$

#### Step 2c: Terminate the inner loop (via $\text{WhF}_{\text{NS}}$)

Re-enter the inner loop from $\sigma_1$:

$$\mathcal{B}[[x > 0]]\sigma_1 = -1 > 0 = ff.$$

Condition is $ff$, so we apply $\text{WhF}_{\text{NS}}$:

$$\frac{}{\langle \texttt{while } x > 0 \texttt{ do } B \texttt{ end}, \sigma_1 \rangle \to \sigma_1} \ (\text{WhF}_{\text{NS}})$$

By composing with the $\text{WhT}_{\text{NS}}$ from Step 2a:
$$\langle W, \sigma_0 \rangle \to \sigma_1.$$

---

### Step 3: Re-check the outer `while y = 0` loop

After executing the body $W$, we reach state $\sigma_1$ where $\sigma_1(x) = -1$ and $\sigma_1(y) = 3$. Re-enter the outer loop from $\sigma_1$:

$$\mathcal{B}[[y = 0]]\sigma_1 = 3 = 0 = ff.$$

Condition is $ff$, so we apply $\text{WhF}_{\text{NS}}$ for the outer loop. This is the **third and final** application of $\text{WhT}_{\text{NS}}$ in the tree — but in fact, it is an application of $\text{WhF}_{\text{NS}}$, not $\text{WhT}_{\text{NS}}$.

The full derivation concludes:
$$\frac{\langle W, \sigma_0 \rangle \to \sigma_1 \quad \frac{}{\langle \texttt{while } y = 0 \texttt{ do } W \texttt{ end}, \sigma_1 \rangle \to \sigma_1} \ (\text{WhF}_{\text{NS}})}{\langle \texttt{while } y = 0 \texttt{ do } W \texttt{ end}, \sigma_0 \rangle \to \sigma_1} \ (\text{WhT}_{\text{NS}})$$

Wait — actually, the structure is:

$$\frac{\langle W, \sigma_0 \rangle \to \sigma_1 \quad \frac{}{\langle \texttt{while } y = 0 \texttt{ do } W \texttt{ end}, \sigma_1 \rangle \to \sigma_1} \ (\text{WhF}_{\text{NS}})}{\langle \texttt{while } y = 0 \texttt{ do } W \texttt{ end}, \sigma_0 \rangle \to \sigma_1} \ (\text{WhT}_{\text{NS}})$$

---

## Full Derivation Tree Structure

$$
\cfrac{
  \cfrac{
    \cfrac{
      \cfrac{
        \langle B, \sigma_0 \rangle \to \sigma_1
      }{
        \langle \texttt{while } x > 0 \texttt{ do } B \texttt{ end}, \sigma_0 \rangle \to \sigma_1
      } \ (\text{WhT}_{\text{NS}})\#2 \quad
      \cfrac{}{\langle \texttt{while } x > 0 \texttt{ do } B \texttt{ end}, \sigma_1 \rangle \to \sigma_1} \ (\text{WhF}_{\text{NS}})
    }{
      \langle W, \sigma_0 \rangle \to \sigma_1
    } \text{ (by transitivity)}
  }{
    \langle \texttt{while } y = 0 \texttt{ do } W \texttt{ end}, \sigma_0 \rangle \to \sigma_1
  } \ (\text{WhT}_{\text{NS}})\#1 \quad
  \cfrac{}{\langle \texttt{while } y = 0 \texttt{ do } W \texttt{ end}, \sigma_1 \rangle \to \sigma_1} \ (\text{WhF}_{\text{NS}})
}{
  \langle \texttt{while } y = 0 \texttt{ do } W \texttt{ end}, \sigma_0 \rangle \to \sigma_1
}
$$

## Summary of $\text{WhT}_{\text{NS}}$ Applications

The $\text{WhT}_{\text{NS}}$ rule is applied exactly **2** times in the derivation tree:

1. **1st application** — the **outer** loop `while y = 0 do ... end`, when it enters the body because $y = 0$ under $\sigma_0$.

2. **2nd application** — the **inner** loop `while x > 0 do ... end`, when it enters the body because $x > 0$ under $\sigma_0$ (specifically, $x = 1$).

No further iterations occur: after one iteration of the inner loop, $x = -1$ (not $> 0$), so the inner loop terminates via $\text{WhF}_{\text{NS}}$. After that, $y = 3$ (not $= 0$), so the outer loop also terminates via $\text{WhF}_{\text{NS}}$.

## Answer

$\boxed{2}$
