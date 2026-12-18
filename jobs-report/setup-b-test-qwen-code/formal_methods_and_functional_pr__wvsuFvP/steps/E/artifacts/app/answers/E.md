# Answer E

**Question:** In the derivation tree for the program
```
while y = 0 do
    while x > 0 do
        x := x - 2;
        y := y + 3
    end
end
```
started from the state \(\sigma_{zero}[x \mapsto 1]\), how many times does this exact state appear (either on the left‑hand side or the right‑hand side of a transition)?

**Reasoning**

1. **Root transition (outer while)**
   
   The whole program is a `while` statement, so the top‑most transition of the big‑step derivation is
   \[\langle\text{while } y = 0 \text{ do } S_{out}, \; \sigma_{0}\rangle \to \sigma_{final}\]
   where \(\sigma_{0}=\sigma_{zero}[x\mapsto 1]\).  This puts \(\sigma_{0}\) on the **left** of a transition – **appearance 1**.

2. **Evaluation of the outer‑loop body**
   
   The body of the outer loop is the inner `while` statement \(S_{out}=\text{while } x>0 \text{ do } S_{in} \text{ end}\).
   By the rule \(\text{WhT}_{NS}\) we need the sub‑derivation
   \[\langle S_{out}, \sigma_{0}\rangle \to \sigma_{1}\]
   This is a **different** transition (a premise of the outer rule) whose left state is again \(\sigma_{0}\).  Hence we count **appearance 2**.

3. **First assignment inside the inner loop body**
   
   The inner loop body is the sequential composition
   \[S_{in}=\; x := x-2;\; y := y+3\]
   The rule \(\text{Seq}_{NS}\) requires the first premise
   \[\langle x:=x-2, \; \sigma_{0}\rangle \to \sigma_{a}\]
   which again uses \(\sigma_{0}\) on the **left** side of a transition.  This is **appearance 3**.

4. **No other transition uses \(\sigma_{0}\)**
   
   - The second assignment uses the intermediate state \(\sigma_{a}\), not \(\sigma_{0}\).
   - The second premise of the inner `while` (the recursive call) is evaluated with the state \(\sigma_{2}\) obtained after the body, which is \(x=-1, y=3\).  Hence \(\sigma_{0}\) does not appear there.
   - All `WhF_{NS}` applications (both for the inner and outer loops) terminate with the state produced after the body, again not \(\sigma_{0}\).
   - No rule produces ``\(\sigma_{0}\)`` on the right‑hand side of a transition, because the program changes the values of `x` and `y`.

5. **Counting rule**
   
   Each occurrence of a state on the left or right of a transition counts separately.  The three occurrences listed above are the only ones involving \(\sigma_{0}\).

**Answer:** 3
