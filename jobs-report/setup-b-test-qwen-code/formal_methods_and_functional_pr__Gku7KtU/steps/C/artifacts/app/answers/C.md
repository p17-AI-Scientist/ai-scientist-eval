# Question C — Count of $\text{Seq}_{\text{NS}}$ applications

## Solution

We trace the derivation and count every application of the $\text{Seq}_{\text{NS}}$ rule.

The program is

$$\texttt{while } y = 0 \texttt{ do } \Bigl(\texttt{while } x > 0 \texttt{ do } (x := x - 2;\; y := y + 3)\texttt{ end}\Bigr)\texttt{ end}$$

with initial state $\sigma_0 = \{x \mapsto 1,\; y \mapsto 0\}$.

---

### Top-level structure

The outermost construct is a **while** statement, not a sequence. Therefore the root of the derivation tree does not involve $\text{Seq}_{\text{NS}}$.

The only **sequential composition** ($;$) in the entire program is the inner statement:

$$x := x - 2;\; y := y + 3$$

This sequence appears as the body of the **inner** $\texttt{while } x > 0$ loop. We must count how many times this body is fully executed.

---

### Derivation trace

1. **Outer while** at $\sigma_0$: guard $\mathcal{B}[\![\,y = 0\,]\!]\sigma_0 = \text{true}$ (since $\sigma_0(y) = 0$). Apply $\text{WhT}_{\text{NS}}$ to enter the body.

2. **Body** is the inner while. Evaluate it from $\sigma_0$:

3. **Inner while** at $\sigma_0$: guard $\mathcal{B}[\![\,x > 0\,]\!]\sigma_0 = \text{true}$ (since $\sigma_0(x) = 1$). Apply $\text{WhT}_{\text{NS}}$ to enter the body.

4. **Inner body** = $x := x - 2;\; y := y + 3$. This is a sequential composition, so $\text{Seq}_{\text{NS}}$ applies:

   $$\frac{
     \langle x := x - 2,\; \sigma_0\rangle \to \sigma_0'
     \qquad
     \langle y := y + 3,\; \sigma_0'\rangle \to \sigma_a
   }{
     \langle x := x - 2;\; y := y + 3,\; \sigma_0\rangle \to \sigma_a
   }\!(\text{Seq}_{\text{NS}}) \quad \leftarrow \textbf{1st application}$$

   - $\sigma_0' = \{x \mapsto -1,\; y \mapsto 0\}$
   - $\sigma_a = \{x \mapsto -1,\; y \mapsto 3\}$

5. **Inner while** re-check at $\sigma_a = \{x \mapsto -1,\; y \mapsto 3\}$: guard $x > 0$ is **false** (since $-1 \ngtr 0$). Apply $\text{WhF}_{\text{NS}}$ to terminate. The inner body is **not** entered again.

6. **Outer while** re-check at $\sigma_a = \{x \mapsto -1,\; y \mapsto 3\}$: guard $y = 0$ is **false** (since $3 \neq 0$). Apply $\text{WhF}_{\text{NS}}$ to terminate. The body is **not** entered again.

---

## Conclusion

The sequence $x := x - 2;\; y := y + 3$ is executed exactly once — during the single iteration of the inner while loop. After that, both loops terminate.

The rule $\text{Seq}_{\text{NS}}$ is applied exactly **1 time**.

**Answer: 1**
