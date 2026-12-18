# Answer A

**Question:** How many times is the rule \(\text{WhF}_{NS}\) applied in the natural‑semantics derivation tree for the given program executed from the state \(\sigma_{zero}[x \mapsto 1]\)?

**Reasoning**

1. The program consists of an *outer* `while y = 0 do … end` and an *inner* `while x > 0 do … end`.
2. Initial state: \(x = 1\), \(y = 0\) (all other variables are 0 by definition of \(\sigma_{zero}\).
3. **First evaluation of the outer loop condition**: \(y = 0\) is true, so the rule \(\text{WhT}_{NS}\) is used and the body (the inner loop) is executed.
4. **First evaluation of the inner loop condition**: \(x > 0\) is true, so \(\text{WhT}_{NS}\) is applied and the body `x := x - 2; y := y + 3` is executed.
   - After the body we obtain the state \(x = -1,\; y = 3\).
5. **Second evaluation of the inner loop condition**: now \(x > 0\) is false. The rule \(\text{WhF}_{NS}\) is applied **once** to terminate the inner `while`.
6. Control returns to the outer loop. **Second evaluation of the outer loop condition**: \(y = 0\) is now false because \(y = 3\). The rule \(\text{WhF}_{NS}\) is applied **once** to terminate the outer `while`.
7. No further loops are entered.

Thus the rule \(\text{WhF}_{NS}\) appears exactly **two** times in the derivation tree: once for the inner `while` and once for the outer `while`.

**Answer:** 2
