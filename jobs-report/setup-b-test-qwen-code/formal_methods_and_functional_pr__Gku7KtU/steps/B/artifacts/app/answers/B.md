# Question B — Count of $\text{WhT}_{\text{NS}}$ applications

## Solution

We retrace the same big-step derivation used in Question A and count every application of the $\text{WhT}_{\text{NS}}$ rule.

The initial state is $\sigma_0 = \{x \mapsto 1,\; y \mapsto 0\}$.

The program is

$$\texttt{while } y = 0 \texttt{ do } \Bigl(\texttt{while } x > 0 \texttt{ do } (x := x - 2;\; y := y + 3)\texttt{ end}\Bigr)\texttt{ end}$$

---

### Outer while — first guard check

$\mathcal{B}[\![\,y = 0\,]\!]\sigma_0 = \text{true}$ since $\sigma_0(y) = 0$.

By $\text{WhT}_{\text{NS}}$ we execute the body and then re-enter the outer while:

$$\frac{
  \langle\text{body},\; \sigma_0\rangle \to \sigma_1
  \qquad
  \langle\text{outer\_while},\; \sigma_1\rangle \to \sigma_f
}{
  \langle\text{outer\_while},\; \sigma_0\rangle \to \sigma_f
}\!(\text{WhT}_{\text{NS}}) \quad \leftarrow \textbf{1st application}$$

---

### Inner while — first guard check (inside body execution)

Now we must evaluate the body, which is the inner while, from $\sigma_0$.

$\mathcal{B}[\![\,x > 0\,]\!]\sigma_0 = \text{true}$ since $\sigma_0(x) = 1$.

By $\text{WhT}_{\text{NS}}$:

$$\frac{
  \langle x := x - 2;\; y := y + 3,\; \sigma_0\rangle \to \sigma_a
  \qquad
  \langle\text{inner\_while},\; \sigma_a\rangle \to \sigma_1
}{
  \langle\text{inner\_while},\; \sigma_0\rangle \to \sigma_1
}\!(\text{WhT}_{\text{NS}}) \quad \leftarrow \textbf{2nd application}$$

### Body execution (for completeness)

- $\langle x := x - 2,\; \sigma_0\rangle \to \sigma_0'$ where $\sigma_0'(x) = \sigma_0(x) - 2 = -1$, so $\sigma_0' = \{x \mapsto -1,\; y \mapsto 0\}$.
- $\langle y := y + 3,\; \sigma_0'\rangle \to \sigma_a$ where $\sigma_a(y) = \sigma_0'(y) + 3 = 3$, so $\sigma_a = \{x \mapsto -1,\; y \mapsto 3\}$.

Hence $\sigma_a = \sigma_1 = \{x \mapsto -1,\; y \mapsto 3\}$.

---

### Inner while — second guard check

$\mathcal{B}[\![\,x > 0\,]\!]\sigma_1$: since $\sigma_1(x) = -1 < 0$, the guard is **false**, so $\text{WhF}_{\text{NS}}$ applies and the inner while terminates with $\sigma_1$. No further $\text{WhT}_{\text{NS}}$ here.

---

### Outer while — second guard check

$\mathcal{B}[\![\,y = 0\,]\!]\sigma_1$: since $\sigma_1(y) = 3 \neq 0$, the guard is **false**, so $\text{WhF}_{\text{NS}}$ applies and the outer while terminates with $\sigma_1$. No further $\text{WhT}_{\text{NS}}$ here.

---

## Conclusion

The rule $\text{WhT}_{\text{NS}}$ is applied exactly **2 times**:

1. **Once for the outer** $\texttt{while } y = 0$ loop — when the program first starts and $\sigma_0(y) = 0$.
2. **Once for the inner** $\texttt{while } x > 0$ loop — during the first (and only) body execution, when $\sigma_0(x) = 1 > 0$.

After that, both loops reach a false guard and each terminates via a single $\text{WhF}_{\text{NS}}$ application.

**Answer: 2**
