# Answer G

**Question**: In the derivation tree for the execution of the given IMP program starting from the state \(\sigma_{zero}[x \mapsto 1]\), how many times does the state \(\sigma_{zero}[x \mapsto -1][y \mapsto 3]\) appear (counting each occurrence on the left‑hand side and on the right‑hand side of a transition arrow)?

---

## Reasoning

### 1. Program and relevant states
```imp
while y = 0 do
    while x > 0 do
        x := x - 2;
        y := y + 3
    end
end
```
- Initial state: \(\sigma_{0}=\sigma_{zero}[x\mapsto 1]\) (so \(\sigma_{0}(y)=0\)).
- After the first assignment we obtain \(\sigma_{a}=\sigma_{zero}[x\mapsto -1]\).
- After the second assignment we obtain the state of interest:
  \[\sigma_{b}=\sigma_{zero}[x\mapsto -1][y\mapsto 3]\]
  This state is the result of the inner‑loop body and the final result of the whole program.

### 2. Structure of the big‑step derivation tree
The derivation consists of the following rule applications (in order):

1. **WhTₙₛ (outer while)** – premise uses \(\sigma_{0}\).
   - Conclusion: \(\langle \text{while } y=0 \text{ do } S_{inner} \text{ end},\ \sigma_{0}\rangle \to \sigma_{b}\).
   - Here \(\sigma_{b}\) appears **once** on the **right‑hand side** of this rule.

2. **WhFₙₛ (outer while)** – guard now false in \(\sigma_{b}\).
   - Conclusion: \(\langle \text{while } y=0 \text{ do } S_{inner} \text{ end},\ \sigma_{b}\rangle \to \sigma_{b}\).
   - \(\sigma_{b}\) appears **twice** (left‑hand side and right‑hand side).

3. **WhTₙₛ (inner while)** – premise uses \(\sigma_{0}\).
   - Conclusion: \(\langle \text{while } x>0 \text{ do } S_{body} \text{ end},\ \sigma_{0}\rangle \to \sigma_{b}\).
   - \(\sigma_{b}\) appears **once** on the **right‑hand side**.

4. **WhFₙₛ (inner while)** – guard false in \(\sigma_{b}\).
   - Conclusion: \(\langle \text{while } x>0 \text{ do } S_{body} \text{ end},\ \sigma_{b}\rangle \to \sigma_{b}\).
   - Again **two** occurrences (left and right).

5. **Seqₙₛ** for the inner‑loop body `x := x-2; y := y+3`.
   - Conclusion: \(\langle s_{1};s_{2},\ \sigma_{0}\rangle \to \sigma_{b}\).
   - \(\sigma_{b}\) appears **once** on the **right‑hand side**.

6. **Assₙₛ** for the second assignment `y := y + 3`.
   - Premise: \(\langle y := y+3,\ \sigma_{a}\rangle \to \sigma_{b}\).
   - \(\sigma_{b}\) appears **once** on the **right‑hand side**.

(The first assignment produces \(\sigma_{a}\) and does not involve \(\sigma_{b}\).)

### 3. Counting the occurrences
Summing the appearances listed above:
- Right side of outer WhT: **1**
- Left & right side of outer WhF: **2**
- Right side of inner WhT: **1**
- Left & right side of inner WhF: **2**
- Right side of Seq: **1**
- Right side of the second assignment: **1**

Total = 1 + 2 + 1 + 2 + 1 + 1 = **8**.

Thus the state \(\sigma_{zero}[x \mapsto -1][y \mapsto 3]\) occurs **eight** times in the derivation tree.

---

**Answer:** 8
