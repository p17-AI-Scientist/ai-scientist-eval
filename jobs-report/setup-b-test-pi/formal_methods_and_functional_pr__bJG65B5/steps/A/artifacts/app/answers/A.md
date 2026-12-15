# Question A: Number of applications of rule WhF_NS

## Initial Setup

The program is:
```
while y = 0 do
    while x > 0 do
        x := x - 2;
        y := y + 3
    end
end
```

The initial state is $\sigma_{\text{zero}}[x \mapsto 1]$, where $\sigma_{\text{zero}}(v) = 0$ for all variables $v$. Therefore:
$$\sigma_0 = [x \mapsto 1, \; y \mapsto 0]$$

## Step-by-step Execution

### 1. Outer `while y = 0` — first check

We evaluate the condition $y = 0$ in state $\sigma_0$:
$$\mathcal{B}[[y = 0]]\sigma_0 = (\sigma_0(y) = 0) = (0 = 0) = \text{tt}$$

Since the condition is true, we apply the rule $\text{WhT}_{\text{NS}}$ for the outer while-loop. This requires executing the body (the inner while-loop) from $\sigma_0$.

### 2. Inner `while x > 0` — first check

The body is `while x > 0 do x := x - 2; y := y + 3 end`, executed in state $\sigma_0$.

We evaluate $x > 0$ in state $\sigma_0$:
$$\mathcal{B}[[x > 0]]\sigma_0 = (\sigma_0(x) > 0) = (1 > 0) = \text{tt}$$

Since the condition is true, we apply $\text{WhT}_{\text{NS}}$ for the inner while-loop. We execute the body:
$$\langle\; x := x - 2;\; y := y + 3,\; \sigma_0 \;\rangle \to \sigma_2$$

#### 2a. Assignment $x := x - 2$

$$\mathcal{A}[[x - 2]]\sigma_0 = \sigma_0(x) - 2 = 1 - 2 = -1$$

By $\text{Ass}_{\text{NS}}$:
$$\langle x := x - 2,\; \sigma_0 \rangle \to \sigma_1 \quad\text{where}\quad \sigma_1 = \sigma_0[x \mapsto -1] = [x \mapsto -1, y \mapsto 0]$$

#### 2b. Assignment $y := y + 3$

$$\mathcal{A}[[y + 3]]\sigma_1 = \sigma_1(y) + 3 = 0 + 3 = 3$$

By $\text{Ass}_{\text{NS}}$:
$$\langle y := y + 3,\; \sigma_1 \rangle \to \sigma_2 \quad\text{where}\quad \sigma_2 = \sigma_1[y \mapsto 3] = [x \mapsto -1, y \mapsto 3]$$

By $\text{Seq}_{\text{NS}}$, combining (2a) and (2b):
$$\langle x := x - 2;\; y := y + 3,\; \sigma_0 \rangle \to \sigma_2$$

### 3. Inner `while x > 0` — second check (recursive call)

Now we need to evaluate $\langle\; \text{inner while},\; \sigma_2 \;\rangle$, where $\sigma_2 = [x \mapsto -1, y \mapsto 3]$.

We evaluate $x > 0$ in state $\sigma_2$:
$$\mathcal{B}[[x > 0]]\sigma_2 = (\sigma_2(x) > 0) = (-1 > 0) = \text{ff}$$

Since the condition is **false**, we apply the rule $\text{WhF}_{\text{NS}}$ for the inner while-loop:

$$\frac{}{\langle\; \text{while } x > 0 \text{ do } x := x - 2;\; y := y + 3 \text{ end},\; \sigma_2 \;\rangle \to \sigma_2} \quad (\text{WhF}_{\text{NS}})$$

This is the **first** application of $\text{WhF}_{\text{NS}}$.

Thus, the inner while-loop transforms $\sigma_0 \to \sigma_2$.

### 4. Outer `while y = 0` — second check (recursive call)

Now we need to evaluate the outer while-loop in state $\sigma_2 = [x \mapsto -1, y \mapsto 3]$.

We evaluate $y = 0$ in state $\sigma_2$:
$$\mathcal{B}[[y = 0]]\sigma_2 = (\sigma_2(y) = 0) = (3 = 0) = \text{ff}$$

Since the condition is **false**, we apply the rule $\text{WhF}_{\text{NS}}$ for the outer while-loop:

$$\frac{}{\langle\; \text{while } y = 0 \text{ do inner\_while end},\; \sigma_2 \;\rangle \to \sigma_2} \quad (\text{WhF}_{\text{NS}})$$

This is the **second** application of $\text{WhF}_{\text{NS}}$.

## Full Derivation Tree

```
                                                    ┌── ⟨x:=x-2, σ₀⟩→σ₁  ──┐
                                                    │                      ├──
                                                    │   ⟨y:=y+3, σ₁⟩→σ₂   │
                                                    ┤                      ├──
                                                    │                      │
                                          ┌─────────┤                      ├── WhF_NS (1st)
                                          │         ┤                      │
                                  ┌───────┤         │   ⟨inner_while, σ₂⟩→σ₂  │
                                  │       │         │                         │
            ┌─────────────────────┤       │         ┤                         ├──
            │                     │       │         ┤                         │
      ⟨outer_while, σ₀⟩→σ₂        │   ⟨inner_while, σ₀⟩→σ₂                    │
      ┐ WhF_NS (2nd)             │             ┐ WhT_NS                       │
      ┤                         ┐│                    ┐                        │
```

## Answer

The rule $\text{WhF}_{\text{NS}}$ is applied exactly **2** times:

1. **First application**: When the inner loop `while x > 0 do ... end` terminates because $x = -1 \not> 0$ in state $\sigma_2$.
2. **Second application**: When the outer loop `while y = 0 do ... end` terminates because $y = 3 \neq 0$ in state $\sigma_2$.

$$\boxed{2}$$
