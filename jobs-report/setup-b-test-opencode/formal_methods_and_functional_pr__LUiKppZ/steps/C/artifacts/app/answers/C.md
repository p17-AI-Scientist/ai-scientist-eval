# Answer to Question C

## Derivation Tree Analysis

### Recall the Statement

The IMP statement $s$ is:
$$\texttt{while } y = 0 \texttt{ do } \; \texttt{while } x > 0 \texttt{ do } \; (x := x - 2 \texttt{ ; } y := y + 3) \texttt{ end} \texttt{ end}$$

The body of the inner while loop is the sequential composition:
$$s_{\text{body}} \equiv x := x - 2 \texttt{ ; } y := y + 3$$

This is the **only** `;` (sequence) construct in the entire program.

---

### Execution Trace

The program executes as follows (summarising the trace from parts A and B):

| Step | State | Event |
|---|---|---|
| σ₀ | $x = 1, y = 0$ | Outer loop check: $y = 0$ → **true** (WhT$_{\text{NS}}$ #1) |
| σ₀ | $x = 1, y = 0$ | Inner loop check: $x > 0$ → **true** (WhT$_{\text{NS}}$ #2) |
| σ₀ | $x = 1, y = 0$ | Execute body: $x := x - 2 \texttt{ ; } y := y + 3$ |
| σ' | $x = -1, y = 0$ | After $x := x - 2$ |
| σ_body | $x = -1, y = 3$ | After $y := y + 3$ |
| σ' | $x = -1, y = 0$ | Inner loop check: $x > 0$ → **false** (WhF$_{\text{NS}}$ #1) |
| σ₁ | $x = -1, y = 3$ | Outer loop check: $y = 0$ → **false** (WhF$_{\text{NS}}$ #2) |

The body $x := x - 2 \texttt{ ; } y := y + 3$ is executed **exactly once**, because:
- The inner loop condition $x > 0$ is true at σ₀ ($x = 1$) and false at σ' ($x = -1$), so the inner loop iterates exactly once.
- No other part of the program contains a sequential composition `;`.

---

### Evaluation of the Body

When the body is executed in state σ₀, the **(Seq$_{\text{NS}}$)** rule is applied:

$$\frac{
  \langle x := x - 2, \; \sigma_0 \;\rangle \to \sigma'
  \qquad
  \langle y := y + 3, \; \sigma' \;\rangle \to \sigma_{\text{body}}
}{
  \langle x := x - 2 \texttt{ ; } y := y + 3, \; \sigma_0 \;\rangle \to \sigma_{\text{body}}
} \quad (\text{Seq}_{\text{NS}})$$

This is the **only** place in the entire derivation tree where a sequential composition is evaluated, because:
1. The outer loop's body is a single while statement (not a sequence), so it does not invoke (Seq$_{\text{NS}}$).
2. The inner loop's body is the only `;` construct in the program.
3. The inner loop executes exactly once (one call to its body), yielding exactly one application of (Seq$_{\text{NS}}$).

---

### Derivation Tree (Focused on Seq$_{\text{NS}}$)

```
(WhT_NS)[outer]
 └── (WhT_NS)[inner]
     └── (Seq_NS)[1]  ← evaluates x:=x-2 ; y:=y+3 at σ₀
         ├── (Ass_NS): x:=x-2 at σ₀ → σ'
         └── (Ass_NS): y:=y+3 at σ' → σ_body
     └── (WhF_NS): inner loop terminates at σ'
 └── (WhF_NS): outer loop terminates at σ₁
```

---

### Answer

The rule **(Seq$_{\text{NS}}$)** is applied **1 time** — once for the single execution of the body $x := x - 2 \texttt{ ; } y := y + 3$ during the inner loop's one iteration.

**Final answer: $\boxed{1}$**
