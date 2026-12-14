# Answer B

**Number of applications of the rule \(\text{WhT}_{NS}\): 2**

---

### Reasoning

The program is

```imp
while y = 0 do
    while x > 0 do
        x := x - 2;
        y := y + 3
    end
end
```

with the initial state \(\sigma_{0}=\sigma_{zero}[x\mapsto 1]\).

#### 1.  Outer ``while y = 0``
* The first evaluation of the guard \(y = 0\) yields *true* (since \(y=0\) initially). Therefore the rule \(\text{WhT}_{NS}\) is applied **once** to step into the body of the outer loop.
* After the body finishes, the guard is evaluated again and the result is *false*; the rule \(\text{WhF}_{NS}\) is used, **not** \(\text{WhT}_{NS}\).

#### 2.  Inner ``while x > 0`` (executed as the body of the outer loop)
* The guard \(x > 0\) is *true* at the start (\(x=1\)). Hence the rule \(\text{WhT}_{NS}\) is applied **once** for this inner loop.
* After executing the two assignments, the state becomes \(x=-1, y=3\). The guard \(x > 0\) is now *false*, so the rule \(\text{WhF}_{NS}\) terminates the inner loop.

#### 3.  Summary of \(\text{WhT}_{NS}\) applications
* One application for the **outer** loop (first guard evaluation).
* One application for the **inner** loop (first guard evaluation).
* No other ``while`` constructs exist.

Thus the derivation tree contains **exactly 2 occurrences of the rule \(\text{WhT}_{NS}\).**
