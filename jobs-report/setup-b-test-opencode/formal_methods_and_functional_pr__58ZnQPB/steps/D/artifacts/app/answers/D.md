# Answer D

**Question**: In the derivation tree for the execution of the given IMP program starting from the state \(\sigma_{zero}[x \mapsto 1]\), how many times is the rule \(\text{Ass}_{NS}\) applied?

---

## Reasoning

The program:

```imp
while y = 0 do
    while x > 0 do
        x := x - 2;
        y := y + 3
    end
end
```

### 1. Initial state
\(\sigma_{0}=\sigma_{zero}[x\mapsto 1]\) with \(\sigma_{0}(y)=0\).

### 2. Outer ``while``
- Guard ``y = 0`` is true in \(\sigma_{0}\), therefore the rule \(\text{WhT}_{NS}\) is applied once and the body (the inner ``while``) is evaluated.

### 3. Inner ``while``
- Guard ``x > 0`` is true in \(\sigma_{0}\) (because \(x=1\)), so \(\text{WhT}_{NS}\) is applied once.
- The body of the inner loop is the sequence
  \(s_{1}; s_{2}\) where
  \(s_{1}=x := x - 2\) and \(s_{2}=y := y + 3\).
- By the rule \(\text{Seq}_{NS}\) the two statements are evaluated in order, each using the assignment rule \(\text{Ass}_{NS}\).
    - **First assignment**: \(x := x - 2\) leads to a new state \(\sigma_{1}\) with \(\sigma_{1}(x)=1-2=-1\) and \(\sigma_{1}(y)=0\).
    - **Second assignment**: \(y := y + 3\) updates the same state to \(\sigma_{2}\) with \(\sigma_{2}(x)=-1\) and \(\sigma_{2}(y)=0+3=3\).
- Thus the rule \(\text{Ass}_{NS}\) is applied **twice** during this single iteration of the inner loop.

### 4. Loop termination
- After the body, the inner guard ``x > 0`` is evaluated in \(\sigma_{2}\); it is false, so the rule \(\text{WhF}_{NS}\) ends the inner loop.
- Control returns to the outer loop; its guard ``y = 0`` is now false (\(y=3\)), so the outer loop also terminates via \(\text{WhF}_{NS}\).

### 5. Counting \(\text{Ass}_{NS}\) applications
- There are **no other assignment statements** in the program.
- Each of the two assignments is executed exactly once, yielding **2** applications of \(\text{Ass}_{NS}\).

---

**Answer:** 2
