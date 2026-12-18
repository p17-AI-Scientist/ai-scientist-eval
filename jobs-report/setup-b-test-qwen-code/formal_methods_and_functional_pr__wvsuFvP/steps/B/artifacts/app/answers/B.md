# Answer B

**Question:** How many times is the rule \(\text{WhT}_{NS}\) applied in the natural‑semantics derivation tree for the given program executed from the state \(\sigma_{zero}[x \mapsto 1]\)?

**Reasoning**

1. The program contains two `while` statements: an *outer* loop `while y = 0 do … end` and an *inner* loop `while x > 0 do … end`.
2. The initial state is \(x = 1\) and \(y = 0\) (all other variables are 0 by the definition of \(\sigma_{zero}\)).
3. **First evaluation of the outer‑loop guard** (`y = 0`). The guard evaluates to true, so the rule \(\text{WhT}_{NS}\) is applied once for the outer loop.
4. Control enters the outer loop body, which is the inner loop.
5. **First evaluation of the inner‑loop guard** (`x > 0`). With \(x = 1\) the guard is true, therefore the rule \(\text{WhT}_{NS}\) is applied a second time, now for the inner loop.
6. The inner‑loop body executes the two assignments, resulting in the state \(x = -1,\; y = 3\).
7. **Second evaluation of the inner‑loop guard** (`x > 0`). The guard is now false, so \(\text{WhF}_{NS}\) terminates the inner loop; no further \(\text{WhT}_{NS}\) is used for the inner loop.
8. Control returns to the outer loop. **Second evaluation of the outer‑loop guard** (`y = 0`). The guard is false because \(y = 3\); the outer loop terminates via \(\text{WhF}_{NS}\).
9. No other `while` statements are encountered.

Therefore the rule \(\text{WhT}_{NS}\) appears exactly **two** times in the derivation tree: once for the outer `while` and once for the inner `while`.

**Answer:** 2
