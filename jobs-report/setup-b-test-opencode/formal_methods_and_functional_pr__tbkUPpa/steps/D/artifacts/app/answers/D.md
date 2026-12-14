# Answer D

**Number of applications of the rule \(\text{Ass}_{NS}\): 2**

---

### Reasoning

The IMP program is

```imp
while y = 0 do
    while x > 0 do
        x := x - 2;
        y := y + 3
    end
end
```

with the initial state \(\sigma_{0}=\sigma_{zero}[x\mapsto 1]\) (i.e. \(x=1\), \(y=0\), all other variables are 0).

#### 1.  Locate the assignment statements
The only occurrence of the assignment operator ``:=`` is inside the body of the **inner** ``while`` loop:

1. ``x := x - 2``
2. ``y := y + 3``

No other part of the program contains an assignment.

#### 2.  How many times does the inner loop execute?
* The outer ``while y = 0`` evaluates true on the first check (because \(y=0\)) and therefore the outer body—namely the inner loop—is executed exactly **once**.
* At the start of that inner loop we have \(x=1\). The guard ``x > 0`` is true, so the inner loop performs one iteration.
* During that iteration the two assignments are executed, after which \(x\) becomes \(-1\) and the guard ``x > 0`` becomes false, terminating the inner loop.
* Consequently each of the two assignment statements is executed **once**.

#### 3.  Counting ``Ass_NS`` applications
* ``x := x - 2`` → one application of ``Ass_NS``.
* ``y := y + 3`` → one application of ``Ass_NS``.
* No further assignments appear.

Hence the derivation tree contains **exactly 2 applications of the rule \(\text{Ass}_{NS}\).**
