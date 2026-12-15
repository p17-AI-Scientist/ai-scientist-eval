**Answer to Question B**

The rule `WhTₙₛ` (the “while‑true” rule) is applied once for each execution of a `while` loop whose guard evaluates to `tt`.  
In the program

```imp
while y = 0 do
    while x > 0 do
        x := x - 2;
        y := y + 3
    end
end
```

executed from the initial state  

\[
\sigma_{0} = \sigma_{\text{zero}}[x\mapsto 1] \quad\text{with}\quad \sigma_{\text{zero}}(y)=0,
\]

the evaluation proceeds as follows.

1. **Outer `while y = 0`**  
   - In the initial state \(y = 0\) holds, therefore the guard is `tt`.  
   - The body (the inner `while`) is executed, and after that the outer loop is re‑checked.  
   - Consequently the rule `WhTₙₛ` is used **once** for the outer loop.

2. **Inner `while x > 0`** (executed in the body of the outer loop)  
   - At the start of the inner loop we have \(x = 1\), so the guard `x > 0` is `tt`.  
   - The body `x := x‑2 ; y := y+3` is executed, after which the state becomes \(x = -1,\; y = 3\).  
   - The inner loop is then re‑checked; now the guard is `ff`, so the rule `WhFₙₛ` is used to terminate it.  
   - Hence the rule `WhTₙₛ` is applied **once** for the inner loop.

No other `while` statement appears in the program, and each loop is entered only once before its guard becomes false. Therefore the total number of applications of `WhTₙₛ` in the whole derivation tree is  

\[
\boxed{2}
\]
