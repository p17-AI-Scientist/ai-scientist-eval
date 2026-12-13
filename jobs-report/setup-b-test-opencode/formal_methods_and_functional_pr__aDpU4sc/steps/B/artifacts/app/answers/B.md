# Answer B

**Number of applications of the rule \(\text{WhT}_{NS}\): 2**

---

### Reasoning

We evaluate the program (see Question A) starting from \(\sigma_{zero}[x\mapsto 1]\).

1. **Outer `while y = 0`**
   * Initially `y = 0` is true, therefore the rule \(\text{WhT}_{NS}\) is used to enter the loop body.
   * This is the **first** occurrence of \(\text{WhT}_{NS}\).

2. **Inner `while x > 0`** (executed as the body of the outer loop)
   * With the initial state `x = 1`, the condition `x > 0` is true, so \(\text{WhT}_{NS}\) is applied again to execute the inner body.
   * This is the **second** occurrence of \(\text{WhT}_{NS}\).

After the inner loop finishes (its condition becomes false) control returns to the outer loop, whose condition is now false (`y = 3`). The outer loop therefore terminates via \(\text{WhF}_{NS}\), not \(\text{WhT}_{NS}\).

No further `while` statements become true, so the rule \(\text{WhT}_{NS}\) is applied exactly **twice** in the entire derivation tree.
