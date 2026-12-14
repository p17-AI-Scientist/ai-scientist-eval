# Solution to Question A

## Answer: 2

The rule $\text{WhF}_{\text{NS}}$ is applied **2 times** in the derivation tree.

---

## Derivation

The statement to execute is:
$$s = \texttt{while } y = 0 \texttt{ do } \big(\texttt{while } x > 0 \texttt{ do } (x := x - 2; \ y := y + 3)\texttt{ end}\big) \texttt{ end}$$

Starting from state $\sigma_0$ where $\sigma_0(x) = 1$ and $\sigma_0(y) = 0$ (since $\sigma_{\text{zero}}(y) = 0$ for all $y$, and we have $\sigma_{\text{zero}}[x \mapsto 1]$).

### Step 1: Evaluate the outer `while`

The outer while has condition $y = 0$. At state $\sigma_0$:
$$\mathcal{B}[[y = 0]]\sigma_0 = \text{tt} \quad (\text{since } \sigma_0(y) = 0)$$

Since the condition is true, we apply the rule $\text{WhT}_{\text{NS}}$ and execute the body (the inner while), reaching an intermediate state $\sigma'$.

### Step 2: Execute the inner `while` body

The body is $\texttt{while } x > 0 \texttt{ do } (x := x - 2; \ y := y + 3) \texttt{ end}$.

At state $\sigma_0$, the condition $x > 0$ holds ($1 > 0$), so $\mathcal{B}[[x > 0]]\sigma_0 = \text{tt}$.
We apply $\text{WhT}_{\text{NS}}$ and execute the body $x := x - 2; \ y := y + 3$:

1. **First assignment** ($x := x - 2$):
   $$\mathcal{A}[[x - 2]]\sigma_0 = \sigma_0(x) - 2 = 1 - 2 = -1$$
   Using $\text{Ass}_{\text{NS}}$: $\langle x := x - 2, \sigma_0 \rangle \to \sigma_1$ where $\sigma_1(x) = -1, \sigma_1(y) = 0$.

2. **Second assignment** ($y := y + 3$):
   $$\mathcal{A}[[y + 3]]\sigma_1 = \sigma_1(y) + 3 = 0 + 3 = 3$$
   Using $\text{Ass}_{\text{NS}}$: $\langle y := y + 3, \sigma_1 \rangle \to \sigma_2$ where $\sigma_2(x) = -1, \sigma_2(y) = 3$.

3. **Sequence** (using $\text{Seq}_{\text{NS}}$):
   $$\langle x := x - 2; \ y := y + 3, \sigma_0 \rangle \to \sigma_2$$

Now we recurse on the inner while at state $\sigma_2$:
$$\mathcal{B}[[x > 0]]\sigma_2 = \text{ff} \quad (\text{since } \sigma_2(x) = -1 \not> 0)$$

The condition is false, so we apply:

> **$\text{WhF}_{\text{NS}}$ application #1:** $\langle \texttt{while } x > 0 \texttt{ do } (x := x - 2; \ y := y + 3) \texttt{ end}, \sigma_2 \rangle \to \sigma_2$

Thus $\langle \texttt{inner while}, \sigma_0 \rangle \to \sigma_2$.

### Step 3: Return to outer `while`

After executing the outer while body, the current state is $\sigma_2 = \{x \mapsto -1, \, y \mapsto 3\}$.

We recurse on the outer while at state $\sigma_2$:
$$\mathcal{B}[[y = 0]]\sigma_2 = \text{ff} \quad (\text{since } \sigma_2(y) = 3 \neq 0)$$

The condition is false, so we apply:

> **$\text{WhF}_{\text{NS}}$ application #2:** $\langle \texttt{while } y = 0 \texttt{ do } (\texttt{inner while}) \texttt{ end}, \sigma_2 \rangle \to \sigma_2$

### Complete derivation tree

```
                    ⟨outer while, σ₀⟩ → σ₂
                  ┌──────────────────┤  WhT_NS  (y=0 at σ₀: true)
                    ⟨inner while, σ₀⟩ → σ₂
                  ┌──────────────────┤  WhT_NS  (x>0 at σ₀: true)
                    ⟨x:=x-2; y:=y+3, σ₀⟩ → σ₂
                  ┌──────────────────┤  Seq_NS
                  │  ⟨x:=x-2, σ₀⟩ → σ₁     Ass_NS
                  │  ⟨y:=y+3, σ₁⟩ → σ₂     Ass_NS
                  └──────────────────┤
                    ⟨inner while, σ₂⟩ → σ₂
                                     └── WhF_NS  (x>0 at σ₂: false)  ← #1

                  └──────────────────┤
                    ⟨outer while, σ₂⟩ → σ₂
                                     └── WhF_NS  (y=0 at σ₂: false)  ← #2
```

### Conclusion

The rule $\text{WhF}_{\text{NS}}$ is applied exactly **2 times**:
1. Once for the **inner while** (when $x = -1$, the condition $x > 0$ is false).
2. Once for the **outer while** (when $y = 3$, the condition $y = 0$ is false).

Final state: $\sigma_2 = \{x \mapsto -1, \ y \mapsto 3\}$.
