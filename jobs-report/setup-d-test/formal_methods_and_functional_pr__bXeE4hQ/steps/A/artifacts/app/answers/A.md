# Answer A

**Number of applications of the rule \(\text{WhF}_{NS}\): 2**

**Reasoning**

The program is
```
while y = 0 do
    while x > 0 do
        x := x - 2;
        y := y + 3
    end
end
```
The initial state is \(\sigma_{zero}[x \mapsto 1]\) i.e. \(x=1,\; y=0\).

1. **Outer while** (`while y = 0 do … end`).
   - The guard `y = 0` evaluates to true, so the rule \(\text{WhT}_{NS}\) is used and the body (the inner while) is executed.

2. **Inner while** (`while x > 0 do … end`).
   - With \(x=1\) the guard `x > 0` is true, again \(\text{WhT}_{NS}\) is used.
   - The body executes the two assignments, yielding the new state \(x = -1,\; y = 3\).
   - The guard `x > 0` is now false, therefore the rule \(\text{WhF}_{NS}\) is applied **once** to terminate the inner loop.

3. Control returns to the outer while. The current state is \(x = -1,\; y = 3\).
   - The guard `y = 0` is false, so the outer loop terminates by applying \(\text{WhF}_{NS}\) **once**.

No other while‑loops are entered, so the rule \(\text{WhF}_{NS}\) is applied exactly **two** times in the whole derivation tree.
