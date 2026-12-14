# Answer A

**Question**: In the derivation tree for the execution of the given IMP program starting from the state \(\sigma_{zero}[x \mapsto 1]\), how many times is the rule \(\text{WhF}_{NS}\) applied?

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

The initial state is \(\sigma_{0} = \sigma_{zero}[x \mapsto 1]\) with \(\sigma_{0}(y)=0\).

### 1. Evaluation of the outer ``while``
- The guard ``y = 0`` is evaluated in \(\sigma_{0}\). Because \(y = 0\) is true, the rule \(\text{WhT}_{NS}\) is applied **once** for the outer loop.
- The body of the outer loop is the inner ``while`` statement.

### 2. Evaluation of the inner ``while`` (first time)
- The guard ``x > 0`` is evaluated in \(\sigma_{0}\). Since \(x = 1\), the guard is true, so the rule \(\text{WhT}_{NS}\) is applied **once** for the inner loop.
- The body consists of the sequence:
    1. ``x := x - 2`` (assignment rule \(\text{Ass}_{NS}\))
    2. ``y := y + 3`` (assignment rule \(\text{Ass}_{NS}\))
- After executing the body we obtain a new state \(\sigma_{1}\) with:
    - \(\sigma_{1}(x) = 1 - 2 = -1\)
    - \(\sigma_{1}(y) = 0 + 3 = 3\)

### 3. Re‑checking the inner ``while`` guard
- The guard ``x > 0`` is now evaluated in \(\sigma_{1}\). Since \(x = -1\) the guard is false, therefore the rule \(\text{WhF}_{NS}\) is applied **once** for the inner loop.
- The inner loop finishes, yielding state \(\sigma_{1}\).

### 4. Re‑checking the outer ``while`` guard
- Control returns to the outer ``while``. Its guard ``y = 0`` is evaluated in \(\sigma_{1}\). Because \(y = 3\) the guard is false, so the rule \(\text{WhF}_{NS}\) is applied **once** for the outer loop.
- The outer loop terminates, and the whole program finishes in state \(\sigma_{1}\).

### 5. Counting ``WhF`` applications
- Inner ``while``: one application of \(\text{WhF}_{NS}\).
- Outer ``while``: one application of \(\text{WhF}_{NS}\).
- No other ``while`` statements occur.

Therefore the total number of applications of the rule \(\text{WhF}_{NS}\) in the derivation tree is **2**.

---

**Answer:** 2
