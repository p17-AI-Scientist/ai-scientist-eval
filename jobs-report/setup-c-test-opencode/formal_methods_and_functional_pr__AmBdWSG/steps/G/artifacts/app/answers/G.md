# Answer (G)

The state **\(\sigma_{zero}[x \mapsto -1][y \mapsto 3]\)** appears **7 times** in the natural‑semantics derivation tree.

**Reasoning**

The program
```text
while y = 0 do
    while x > 0 do
        x := x - 2;
        y := y + 3
    end
end
```
starts from the initial state \(\sigma_{0}=\sigma_{zero}[x\mapsto 1]\) (so \(y=0\)).

### Execution (big‑step) outline
1. **Outer `while` guard true** – apply `WhT_{NS}`.
2. **Inner `while` guard true** – apply `WhT_{NS}`.
3. **Inner‑loop body** is a sequence:
   * `x := x - 2` (rule `Ass_{NS}`) produces \(\sigma_{1}=\sigma_{zero}[x\mapsto -1]\).
   * `y := y + 3` (rule `Ass_{NS}`) produces \(\sigma_{2}=\sigma_{zero}[x\mapsto -1][y\mapsto 3]\).
   * `Seq_{NS}` combines the two assignments, yielding the body state \(\sigma_{2}\).
4. **Inner `while` termination** – the guard `x>0` is now false, so `WhF_{NS}` is applied to \(\sigma_{2}\), giving the transition
   \[\langle \text{while } x>0 \text{ do … end},\; \sigma_{2}\rangle \to \sigma_{2}\].
5. **Outer `while` termination** – after the inner loop, `y=3`, so the outer guard `y=0` is false; `WhF_{NS}` is applied to the same state \(\sigma_{2}\):
   \[\langle \text{while } y=0 \text{ do … end},\; \sigma_{2}\rangle \to \sigma_{2}\].
6. The conclusion of the outer `WhT_{NS}` rule also has \(\sigma_{2}\) as its right‑hand side, because the whole program evaluates to that state.

### Counting appearances of \(\sigma_{2}\)
Every occurrence of a state on the left‑hand or right‑hand side of a transition counts.

| Transition (rule)                              | Left‑hand side state | Right‑hand side state |
|-----------------------------------------------|---------------------|----------------------|
| `Ass_{NS}` on `y := y + 3`                    | \(\sigma_{1}\)      | **\(\sigma_{2}\)** |
| `WhT_{NS}` for inner `while` (premise)        | –                   | **\(\sigma_{2}\)** |
| `WhF_{NS}` for inner `while`                  | **\(\sigma_{2}\)** | **\(\sigma_{2}\)** |
| `WhT_{NS}` for outer `while` (conclusion)    | –                   | **\(\sigma_{2}\)** |
| `WhF_{NS}` for outer `while`                  | **\(\sigma_{2}\)** | **\(\sigma_{2}\)** |

Counting the entries in the table:
- Right side of `Ass_{NS}` on `y := y + 3` → 1
- Right side of inner `WhT_{NS}` premise → 1
- Left side of inner `WhF_{NS}` → 1
- Right side of inner `WhF_{NS}` → 1
- Right side of outer `WhT_{NS}` conclusion → 1
- Left side of outer `WhF_{NS}` → 1
- Right side of outer `WhF_{NS}` → 1

Total appearances = **7**.
