# Solution: Count of Appearances of $\sigma_{\text{zero}}[x \mapsto -1][y \mapsto 3]$

## Identifying the Target State

The target state is $\sigma_{\text{zero}}[x \mapsto -1][y \mapsto 3]$, meaning $x$ maps to $-1$, $y$ maps to $3$, and every other variable maps to $0$.

From the derivation in part A:
- $\sigma_0 = \sigma_{\text{zero}}[x \mapsto 1]$ (initial state),
- $\sigma_{1a} = \sigma_0[x \mapsto -1] = \sigma_{\text{zero}}[x \mapsto -1]$ (after first assignment),
- $\sigma_1 = \sigma_{1a}[y \mapsto 3] = \sigma_{\text{zero}}[x \mapsto -1][y \mapsto 3]$.

Thus the target state $\sigma_{\text{zero}}[x \mapsto -1][y \mapsto 3]$ is exactly $\sigma_1$ from the derivation, i.e. the state with $\sigma_1(x) = -1$ and $\sigma_1(y) = 3$.

## Derivation Tree

The derivation tree for executing the outer `while y = 0 do W end` starting from $\sigma_0$ has the following structure (bottom-up):

```
                          N6: WhT_NS (outer loop)
                 ⟨outer_while, σ₀⟩ → σ₁
                   ┌───────────────┴───────────────┐
                   │                               │
            N5: WhT_NS                       N7: WhF_NS
         (inner loop body)              (outer loop terminates)
      ⟨inner_while, σ₀⟩ → σ₁        ⟨outer_while, σ₁⟩ → σ₁
            ┌──────────┴──────────┐
            │                     │
       N3: Seq_NS           N4: WhF_NS
    (body B execution)    (inner loop terminates)
   ⟨B, σ₀⟩ → σ₁      ⟨inner_while, σ₁⟩ → σ₁
       ┌──────┴──────┐
       │             │
     N1:           N2:
   Ass_NS (x:=...) Ass_NS (y:=...)
⟨x:=x-2,σ₀⟩→σ_1a  ⟨y:=y+3,σ_1a⟩→σ₁
```

## Enumerating All Appearances

We now list every judgment (transition) in the derivation tree and count how many times the target state $\sigma_1 = \sigma_{\text{zero}}[x \mapsto -1][y \mapsto 3]$ appears in it. Per the problem statement, a state appearing on the left side of a transition counts as 1 appearance, and on the right side counts as another.

| Node | Rule | Judgment | $\sigma_1$ on left? | $\sigma_1$ on right? | Count |
|------|------|----------|---------------------|----------------------|-------|
| N1 | $\text{Ass}_{\text{NS}}$ | $\langle x := x - 2, \sigma_0 \rangle \to \sigma_{1a}$ | No | No | 0 |
| N2 | $\text{Ass}_{\text{NS}}$ | $\langle y := y + 3, \sigma_{1a} \rangle \to \sigma_1$ | No | **Yes** | 1 |
| N3 | $\text{Seq}_{\text{NS}}$ | $\langle x := x - 2 \texttt{;} \; y := y + 3, \sigma_0 \rangle \to \sigma_1$ | No | **Yes** | 1 |
| N4 | $\text{WhF}_{\text{NS}}$ | $\langle W, \sigma_1 \rangle \to \sigma_1$ | **Yes** | **Yes** | 2 |
| N5 | $\text{WhT}_{\text{NS}}$ | $\langle W, \sigma_0 \rangle \to \sigma_1$ | No | **Yes** | 1 |
| N7 | $\text{WhF}_{\text{NS}}$ | $\langle S, \sigma_1 \rangle \to \sigma_1$ | **Yes** | **Yes** | 2 |
| N6 | $\text{WhT}_{\text{NS}}$ | $\langle S, \sigma_0 \rangle \to \sigma_1$ | No | **Yes** | 1 |

where:
- $W \equiv \texttt{while } x > 0 \texttt{ do } B \texttt{ end}$,
- $B \equiv x := x - 2 \texttt{;} \; y := y + 3$,
- $S \equiv \texttt{while } y = 0 \texttt{ do } W \texttt{ end}$.

## Detailed Breakdown

**1. Node N2 ($\text{Ass}_{\text{NS}}$ for $y := y + 3$):**
The judgment $\langle y := y + 3, \sigma_{1a} \rangle \to \sigma_1$ has $\sigma_1$ on the **right** side only. → **1 appearance**.

**2. Node N3 ($\text{Seq}_{\text{NS}}$ for $B$):**
The conclusion $\langle B, \sigma_0 \rangle \to \sigma_1$ has $\sigma_1$ on the **right** side only. → **1 appearance**.

**3. Node N4 ($\text{WhF}_{\text{NS}}$ for the inner loop):**
The judgment $\langle W, \sigma_1 \rangle \to \sigma_1$ has $\sigma_1$ on **both** the left and right sides (the inner loop condition $x > 0$ evaluates to $ff$ under $\sigma_1$, since $x = -1 \leq 0$). → **2 appearances**.

**4. Node N5 ($\text{WhT}_{\text{NS}}$ for the inner loop):**
The conclusion $\langle W, \sigma_0 \rangle \to \sigma_1$ has $\sigma_1$ on the **right** side only. (The premises involve $\sigma_0$ and $\sigma_1$ but $\sigma_1$'s appearances in the premises are accounted for in other nodes as the edges connecting to it.) → **1 appearance**.

**5. Node N7 ($\text{WhF}_{\text{NS}}$ for the outer loop):**
The judgment $\langle S, \sigma_1 \rangle \to \sigma_1$ has $\sigma_1$ on **both** the left and right sides (the outer loop condition $y = 0$ evaluates to $ff$ under $\sigma_1$, since $y = 3 \neq 0$). → **2 appearances**.

**6. Node N6 ($\text{WhT}_{\text{NS}}$ for the outer loop):**
The root conclusion $\langle S, \sigma_0 \rangle \to \sigma_1$ has $\sigma_1$ on the **right** side only. → **1 appearance**.

## Summary

$$0 + 1 + 1 + 2 + 1 + 2 + 1 = 8$$

## Answer

$\boxed{8}$
