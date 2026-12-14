# Answer A

**Number of applications of the rule \(\text{WhF}_{NS}\): 2**

---

### Reasoning

We evaluate the program

```imp
while y = 0 do
    while x > 0 do
        x := x - 2;
        y := y + 3
    end
end
```

starting from the state \(\sigma_{zero}[x \mapsto 1]\) where every variable is initially 0, i.e.

* \(\sigma_{0}(x)=1\)
* \(\sigma_{0}(y)=0\)
* \(\sigma_{0}(z)=0\) for any other variable \(z\).

---

#### 1.  Outer ``while y = 0``
* **First test**: \(y = 0\) evaluates to *true* (\(tt\)). Hence the rule \(\text{WhT}_{NS}\) is used.
* After executing the body (the inner ``while``) we obtain a new state \(\sigma_{1}\) and then re‑enter the outer ``while``.
* **Second test**: now \(y = 3\), which evaluates to *false* (\(ff\)). The rule \(\text{WhF}_{NS}\) is applied once, terminating the outer loop.

---

#### 2.  Inner ``while x > 0`` (executed once as the body of the outer loop)
* **First test**: \(x > 0\) is *true* (\(tt\)) because \(x = 1\). We therefore apply \(\text{WhT}_{NS}\).
* **Body** (a sequence):
  1. ``x := x - 2`` → \(x\) becomes \(-1\).
  2. ``y := y + 3`` → \(y\) becomes \(3\).
  The resulting state after the body is \(\sigma_{1}\) with \(x = -1\) and \(y = 3\).
* **Second test**: with the new state, the guard \(x > 0\) evaluates to *false* (\(ff\)). Hence the rule \(\text{WhF}_{NS}\) is applied once, terminating the inner loop.

---

#### 3.  Counting ``WhF`` applications
* One application for the **inner** ``while`` termination.
* One application for the **outer** ``while`` termination.
* No other ``while`` constructs appear in the program.

Therefore the derivation tree contains **exactly 2 occurrences of the rule \(\text{WhF}_{NS}\).**
