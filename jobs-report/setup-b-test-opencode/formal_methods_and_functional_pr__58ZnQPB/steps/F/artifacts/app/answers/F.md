# Answer F

**Question**: In the derivation tree for the execution of the given IMP program starting from the state \(\sigma_{zero}[x \mapsto 1]\), how many times does the state \(\sigma_{zero}[x \mapsto -1]\) appear (counting each occurrence on the left‑hand side and on the right‑hand side of a transition arrow)?

---

## Reasoning

### 1. Program and initial state
```imp
while y = 0 do
    while x > 0 do
        x := x - 2;
        y := y + 3
    end
end
```
Initial state:
\[\sigma_{0}=\sigma_{zero}[x\mapsto 1]\]
with \(\sigma_{0}(y)=0\) (all other variables are 0).

### 2. Execution steps (big‑step derivation)
1. **Outer while guard** (`y = 0`) is true in \(\sigma_{0}\) → rule \(\text{WhT}_{NS}\).
2. **Inner while guard** (`x > 0`) is true in \(\sigma_{0}\) → rule \(\text{WhT}_{NS}\).
3. **Body of inner while** is the sequence
   \(s_{1};s_{2}\) with
   - \(s_{1}=x := x-2\)
   - \(s_{2}=y := y+3\).
   The rule \(\text{Seq}_{NS}\) splits the evaluation.
4. **First assignment** (`x := x-2`)
   \[\langle x := x-2,\ \sigma_{0}\rangle \to \sigma_{a}\]
   where
   \[\sigma_{a}=\sigma_{0}[x \mapsto \mathcal{A}[[x-2]]\sigma_{0}]=\sigma_{zero}[x\mapsto -1]\]
   (the value of \(y\) is still 0).
5. **Second assignment** (`y := y+3`)
   \[\langle y := y+3,\ \sigma_{a}\rangle \to \sigma_{b}\]
   where \(\sigma_{b}=\sigma_{a}[y \mapsto 3]=\sigma_{zero}[x\mapsto -1,\ y\mapsto 3]\).
6. After the sequence the inner guard `x > 0` is re‑evaluated in \(\sigma_{b}\) and is false, so rule \(\text{WhF}_{NS}\) terminates the inner loop, returning \(\sigma_{b}\).
7. The outer guard `y = 0` is re‑evaluated in \(\sigma_{b}\) and is false, so rule \(\text{WhF}_{NS}\) terminates the outer loop, yielding the final state \(\sigma_{b}\).

### 3. Where does \(\sigma_{zero}[x \mapsto -1]\) occur?
- **Right‑hand side** of the first assignment transition (step 4). This is one appearance.
- **Left‑hand side** of the second assignment transition (step 5). This is a second appearance.
- No other rule in the derivation uses this state: the inner‑while guard after the body uses \(\sigma_{b}\), not \(\sigma_{a}\); the outer while also never sees \(\sigma_{a}\).

Thus the state \(\sigma_{zero}[x \mapsto -1]\) appears **exactly twice** in the derivation tree.

---

**Answer:** 2
