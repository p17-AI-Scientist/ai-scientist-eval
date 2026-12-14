# Answer B

**Question**: In the derivation tree for the execution of the given IMP program starting from the state \(\sigma_{zero}[x \mapsto 1]\), how many times is the rule \(\text{WhT}_{NS}\) applied?

---

## Reasoning

The program is

```imp
while y = 0 do
    while x > 0 do
        x := x - 2;
        y := y + 3
    end
end
```

The initial state is \(\sigma_{0}=\sigma_{zero}[x\mapsto 1]\) with \(\sigma_{0}(y)=0\).

### 1. Outer ``while`` guard evaluation
- In \(\sigma_{0}\) the guard ``y = 0`` evaluates to **true** because \(y\) is 0.
- According to the natural‑semantics rule \(\text{WhT}_{NS}\) we therefore apply this rule **once** for the outer loop and proceed to evaluate its body (the inner ``while``).

### 2. Inner ``while`` guard evaluation (first iteration)
- In the same state \(\sigma_{0}\) the guard ``x > 0`` evaluates to **true** because \(x = 1\).
- Hence the rule \(\text{WhT}_{NS}\) is applied **once** for the inner loop, after which the body (the two assignments) is executed.

### 3. After executing the inner body
- The assignments change the state to \(\sigma_{1}\) where:
  - \(\sigma_{1}(x) = 1 - 2 = -1\)
  - \(\sigma_{1}(y) = 0 + 3 = 3\)
- The inner guard is now false, so the rule \(\text{WhF}_{NS}\) (not \(\text{WhT}_{NS}\)) will be used for the inner loop.

### 4. Re‑checking the outer ``while`` guard
- Control returns to the outer loop. In \(\sigma_{1}\) the guard ``y = 0`` evaluates to **false** (since \(y = 3\)).
- Consequently the rule \(\text{WhF}_{NS}\) is applied for the outer loop; no further \(\text{WhT}_{NS}\) applications occur.

### 5. Counting ``WhT`` applications
- Outer ``while``: 1 application of \(\text{WhT}_{NS}\).
- Inner ``while``: 1 application of \(\text{WhT}_{NS}\).
- No other ``while`` statements exist.

Hence the total number of applications of the rule \(\text{WhT}_{NS}\) in the whole derivation tree is **2**.

---

**Answer:** 2
