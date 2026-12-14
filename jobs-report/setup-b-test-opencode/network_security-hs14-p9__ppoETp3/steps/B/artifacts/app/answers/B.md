# Question B: Polymorphism Techniques

In malware research, *polymorphism* refers to the ability of a malicious program to change its binary representation on each infection while preserving its original functionality.  Four common techniques are described below, each followed by a short illustrative code fragment.

---

## 1. Instruction Substitution (Equivalence Transformations)

**Idea** – Replace an instruction with another sequence that has the same architectural effect.  The CPU state after the substitution is identical, so the program’s semantics are unchanged.

**Typical substitutions** (x86 example):
* `xor eax, eax`  ↔ `sub eax, eax`
* `mov reg, imm`  ↔ `push imm; pop reg`
* `add eax, 1`    ↔ `inc eax`

**Why it works** – The assembler translates each substitution into different machine‑code bytes, but the resulting state transition on the registers/memory is identical.  Since the rest of the program observes only the final state, the behaviour is unchanged.

**Code example** (C source that will be compiled to x86):

```c
// Original
int zero = 0;
int a = 5;
int b = a ^ a; // XOR clears register, sets b to 0

// Substituted version – uses subtraction instead of XOR
int zero = 0;
int a = 5;
int b = a - a; // Same effect: b becomes 0
```

Both versions produce the same machine code for `b`'s initialization after compilation, except for the opcode bytes, thereby mutating the binary while preserving functionality.

---

## 2. Register Renaming / Operand Swapping

**Idea** – Change the registers used for temporary values, or swap source/destination operands when the operation is symmetric.  The logical computation remains the same, but the register allocation differs, leading to a different binary layout.

**Why it works** – Modern CPUs treat registers as interchangeable storage locations; as long as the data flow graph is unchanged, the program’s observable behaviour is identical.

**Code example** (x86 assembly snippet):

```asm
; Original – uses EAX and EBX
    mov    eax, [ptr]    ; load value
    add    ebx, eax      ; add to accumulator

; Renamed – uses ECX and EDX
    mov    ecx, [ptr]    ; load value into a different register
    add    edx, ecx      ; same addition, but registers swapped
```

The two snippets compute the same result; only the register encodings differ, which changes the binary signature.

---

## 3. Junk / NOP Insertion and Code Reordering

**Idea** – Insert harmless instructions (NOPs, `xor reg, reg`, `push/pop` pairs) or reorder independent statements.  The program’s control‑flow graph remains the same, but the instruction stream changes.

**Why it works** – NOPs have no effect on the CPU state.  Reordering is safe when the statements have no data dependencies (i.e., they are *statistically independent*), preserving functional equivalence.

**Code example** (C code with independent statements):

```c
// Original order
int x = 10;
int y = 20;
int z = x + y;
```

```c
// Mutated version – inserted NOP‑like operations and swapped order
int dummy = 0;          // does nothing (could be compiled to xor eax,eax)
int y = 20;             // original second line moved up
int x = 10;             // original first line moved down
int z = x + y;          // unchanged computation
```

When compiled, the additional dummy variable typically yields a `xor reg,reg` or similar instruction that does not affect program semantics, while the reordered assignments are still valid because `x` and `y` are independent.

---

## 4. Control‑Flow Obfuscation (Opaque Predicates)

**Idea** – Replace a direct jump or call with a conditional branch that uses an *opaque predicate*: a condition that is always true (or always false) but difficult for static analysis to prove.  The actual execution path is unchanged, yet the binary contains extra branches and potentially dead code.

**Why it works** – At runtime the predicate evaluates to a known constant, so the same block is always taken.  The added dead code is never executed, preserving functional behaviour.

**Code example** (C with macro‑based opaque predicate):

```c
#include <stdint.h>

static inline int always_true() {
    // 0xDEADBEEF is a constant; the expression is mathematically always true
    return (0xDEADBEEF & 0x1) == 1;   // evaluates to 1
}

void payload() {
    // Original straight‑line code
    do_something();
    do_other();
}

void obfuscated_payload() {
    if (always_true()) {
        do_something();
    } else {
        // dead code – never reached
        unreachable_function();
    }
    // The second call is unconditional, identical to the original
    do_other();
}
```

The function `always_true()` is an opaque predicate; the compiler will generate a conditional branch, an extra basic block with dead code, and possibly additional instructions, thereby mutating the binary while the executed path (and thus the observable effect) matches the original.

---

### Summary

| Technique                       | How it mutates the binary | Reason functional equivalence is retained |
|--------------------------------|---------------------------|-------------------------------------------|
| Instruction substitution       | Different op‑codes for the same operation | Semantically identical CPU state transitions |
| Register renaming / operand swapping | Different register encodings | Registers are interchangeable containers |
| Junk insertion & reordering    | Extra NOP‑like instructions, changed statement order | Inserted instructions are side‑effect‑free; reordered statements are independent |
| Control‑flow obfuscation (opaque predicates) | Added conditional branches and dead blocks | Predicate always evaluates to the same value, so execution follows the original path |

These techniques are commonly employed by polymorphic malware families to generate a large number of distinct binaries that defeat signature‑based detection while still delivering the same malicious payload.