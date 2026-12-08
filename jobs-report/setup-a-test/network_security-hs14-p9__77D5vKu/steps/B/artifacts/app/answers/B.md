# Question B: Polymorphism Techniques

Polymorphism means producing different syntactic/code-level variants of the same program while preserving its observable behavior: same inputs must produce the same outputs and same relevant side effects. The examples below are benign illustrations. In real code, semantic equivalence must be checked with respect to flags, aliasing, exceptions, volatile accesses, and compiler undefined behavior.

## 1. Instruction substitution

Replace an instruction or instruction sequence with a different sequence that computes the same result. This is one of the simplest mutation techniques.

Example on x86, assuming flags are not used afterward:

```asm
; Original
mov eax, 0

; Mutated
xor eax, eax
```

Both set `eax` to zero. The mutation is behavior-preserving only if the differing flag effects of `mov` and `xor` are not observable by later code.

Another example:

```asm
; Original
add eax, 1

; Mutated
lea eax, [eax + 1]
```

Both increment `eax`. Again, `lea` does not set flags like `add`, so this is equivalent only when the flags are dead.

## 2. Register renaming / variable renaming

Use a different register or local variable for the same temporary value. Since the value is private to the computation, renaming does not change the result.

Example in C:

```c
// Original
int f(int x) {
    int y = x + 1;
    return y * 2;
}

// Mutated
int f(int x) {
    int z = x + 1;
    return z * 2;
}
```

The local name `y` is irrelevant to the function’s observable behavior; only the computed value matters.

Assembly version:

```asm
; Original
mov eax, [x]
add eax, 1
mov [result], eax

; Mutated
mov ecx, [x]
add ecx, 1
mov [result], ecx
```

This is equivalent if `eax`/`ecx` are not live or observable after the shown fragment.

## 3. Dead-code insertion / opaque predicates

Insert code that is never executed or whose execution has no effect on the result. Opaque predicates are conditions that are always true or always false but are not obvious syntactically.

Example:

```c
// Original
int f(int x) {
    return x + 1;
}

// Mutated
int f(int x) {
    int t = x;
    if ((x ^ x) == 0) {   // always true for integers
        t = t + 0;        // no effect
    }
    return t + 1;
}
```

The expression `x ^ x` is always zero, so the branch is always taken, but the added assignment changes nothing. More generally, one can insert `nop` instructions, unreachable blocks, or computations whose results are discarded.

## 4. Code reordering / basic-block permutation

Reorder independent instructions or basic blocks so that the machine code layout changes while the data dependences are preserved.

Example:

```c
// Original
int f(int x, int y) {
    int a = x + 1;
    int b = y + 2;
    return a * b;
}

// Mutated
int f(int x, int y) {
    int b = y + 2;
    int a = x + 1;
    return a * b;
}
```

The two assignments are independent, so swapping them preserves the result. In assembly, independent instructions can similarly be scheduled in a different order:

```asm
; Original
mov eax, [x]
add eax, 1
mov ebx, [y]
add ebx, 2

; Mutated
mov ebx, [y]
add ebx, 2
mov eax, [x]
add eax, 1
```

This remains equivalent as long as there are no aliasing writes, volatile accesses, or flag dependences that make the order observable.

## Summary

The four techniques are:

1. **Instruction substitution**: replace instructions with equivalent ones.
2. **Register/variable renaming**: use different temporaries.
3. **Dead-code insertion / opaque predicates**: add semantically irrelevant code.
4. **Code reordering**: permute independent instructions or blocks.

Each mutation must preserve the program’s observable semantics; otherwise it is not polymorphism but a behavioral change.
