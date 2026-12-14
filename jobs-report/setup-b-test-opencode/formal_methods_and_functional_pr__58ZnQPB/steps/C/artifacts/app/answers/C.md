# Answer C

**Question**: In the derivation tree for the execution of the given IMP program starting from the state \(\sigma_{zero}[x \mapsto 1]\), how many times is the rule \(\text{Seq}_{NS}\) applied?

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

### 1. Structure of the program
- The *outer* construct is a single `while` statement; its body is the *inner* `while` statement.
- The *inner* `while` statement’s body is the **sequence**
  \(\;s_1 ; s_2\) where
    - \(s_1 \equiv x := x - 2\)
    - \(s_2 \equiv y := y + 3\).
- No other `;` operators appear in the program.

### 2. When is \(\text{Seq}_{NS}\) used?
The rule \(\text{Seq}_{NS}\) is applied exactly when the big‑step judgment needs to evaluate a statement of the form \(s_1 ; s_2\). It reduces the judgment to two sub‑judgments, one for \(s_1\) and one for \(s_2\).

In our program the only place where a `;` occurs is inside the inner loop body, so that is the *only* place where the rule can be used.

### 3. How many times does the inner loop iterate?
- Initial state \(\sigma_0 = \sigma_{zero}[x \mapsto 1]\) with \(\sigma_0(y)=0\).
- Guard `x > 0` is true, thus the inner loop executes **once**. After the body the state becomes \(\sigma_1\) with \(x = -1\) and \(y = 3\).
- The guard `x > 0` is then false, so the loop stops.

Because the body is evaluated exactly **once**, the rule \(\text{Seq}_{NS}\) is invoked exactly **once**.

### 4. No other sequences
- The outer while’s body is a single `while`, not a sequence, therefore the rule is not applied there.
- The two assignment statements themselves each use the \(\text{Ass}_{NS}\) rule, not \(\text{Seq}_{NS}\).

### 5. Counting applications
- Inner loop body (one iteration): 1 application of \(\text{Seq}_{NS}\).
- All other parts: 0 applications.

**Total number of \(\text{Seq}_{NS}\) applications: 1**.

---

**Answer:** 1
