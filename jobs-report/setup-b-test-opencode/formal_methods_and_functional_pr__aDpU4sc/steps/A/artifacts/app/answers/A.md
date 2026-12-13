# Answer A

**Number of applications of the rule \(\text{WhF}_{NS}\): 2**

---

### Reasoning

We evaluate the statement

```
while y = 0 do
    while x > 0 do
        x := x - 2;
        y := y + 3
    end
end
```

starting from the state \(\sigma_{zero}[x \mapsto 1]\) (so initially \(x=1\) and \(y=0\)).

1. **First evaluation of the outer `while`**
   * Condition `y = 0` evaluates to *true* (\(y=0\)).
   * Therefore the rule \(\text{WhT}_{NS}\) is applied, and we evaluate the body – the inner `while`.

2. **First evaluation of the inner `while`**
   * Condition `x > 0` evaluates to *true* (\(x=1\)).
   * Again we use \(\text{WhT}_{NS}\) and execute the body `x := x - 2; y := y + 3`.
   * After the two assignments we obtain the state \(\sigma_1\) with \(x = -1\) and \(y = 3\).

3. **Second evaluation of the inner `while`**
   * Condition `x > 0` now evaluates to *false* (\(x=-1\)).
   * Here the rule \(\text{WhF}_{NS}\) is applied, and the inner loop terminates, returning the state \(\sigma_1\).
   * This is the **first** use of \(\text{WhF}_{NS}\).

4. **Second evaluation of the outer `while`**
   * After the inner loop finishes, we return to the outer loop with state \(\sigma_1\).
   * Condition `y = 0` now evaluates to *false* (\(y=3\)).
   * The rule \(\text{WhF}_{NS}\) is applied, terminating the outer loop.
   * This is the **second** use of \(\text{WhF}_{NS}\).

No other `while` statements are present, and both loops terminate after exactly one false‑condition test each. Hence the rule \(\text{WhF}_{NS}\) appears **twice** in the natural‑semantics derivation tree.
