# Question B – Polymorphism Techniques (4 points)

Below are four common *code‑mutation* (polymorphic) techniques that malware authors use to change the binary’s appearance while preserving its original behaviour.  For each technique a short illustrative snippet is provided.

---

## 1. Instruction Substitution / Equivalent Opcodes

**Idea** – Replace an instruction with another sequence that produces the same result.  This works because many CPU instructions are *semantically equivalent* (e.g., `xor reg, reg` vs. `sub reg, reg`).

**Example (x86‑64 AT&T syntax)**
```asm
    ; Original instruction – clear EAX
    xor    %eax, %eax          ; 2 bytes: 31 C0

    ; Substituted version – same effect, different bytes
    sub    $0x0, %eax          ; 3 bytes: 83 E8 00
```
Both variants leave `EAX` equal to 0, but the resulting machine‑code differs, breaking simple signature‑based detection.

---

## 2. Register Renaming

**Idea** – Use a different set of registers for the same computation.  Since the CPU architecture defines a fixed number of general‑purpose registers, swapping them does not affect the program logic as long as the data flow is updated accordingly.

**Example (C code compiled to x86‑64)**
```c
/* Variant A */
int add(int a, int b) {
    int result = a + b;   // uses %eax for result
    return result;
}

/* Variant B – register renaming (conceptual) */
int add(int a, int b) {
    int tmp = a + b;       // compiler will now keep the value in %ebx
    return tmp;
}
```
Compiling the two versions yields binaries that differ in the registers used (`%eax` vs `%ebx`) while the observable behaviour remains identical.

---

## 3. Control‑Flow Flattening with Opaque Predicates

**Idea** – Replace a straightforward control‑flow graph with a *flattened* dispatcher loop that decides which block to execute based on a state variable.  Opaque predicates (expressions whose outcome is known at compile‑time but hard to prove) are injected to keep the original branches logically equivalent.

**Example (C‑like pseudo‑code)**
```c
/* Original linear code */
if (x > 0) {
    foo();
} else {
    bar();
}

/* Flattened version */
int state = 0;                     // 0 → test, 1 → foo, 2 → bar
while (1) {
    switch (state) {
        case 0:                    // opaque predicate, always true
            if ((x > 0) && (x*0 == 0))   // second conjunct is always true
                state = 1;               // go to foo
            else
                state = 2;               // go to bar
            break;
        case 1:
            foo();
            break;                 // exit dispatcher
        case 2:
            bar();
            break;                 // exit dispatcher
    }
    break;                         // leave while‑loop after one iteration
}
```
The logical outcome (calling `foo` or `bar`) is unchanged, but the binary now contains a dispatcher and opaque predicates, confusing static analysis.

---

## 4. Dead‑Code / Junk Insertion

**Idea** – Insert instructions that have no effect on program state (e.g., `NOP`, `MOV reg, reg`, or calculations whose result is discarded).  The extra bytes increase entropy and defeat byte‑pattern matching.

**Example (C compiled to assembly)**
```asm
    ; Original sequence
    mov    %edi, %eax          ; copy argument
    add    $0x5, %eax          ; real work
    ret

    ; With dead‑code
    mov    %edi, %eax          ; copy argument
    nop                         ; harmless
    mov    %eax, %eax          ; register‑to‑same‑register, no effect
    add    $0x5, %eax          ; real work
    xor    %ebx, %ebx          ; dead code, result never used
    ret
```
The functional behaviour (returning `arg+5`) is the same, yet the added `nop`, `mov reg, reg`, and `xor` instructions diversify the binary’s byte pattern.

---

### Summary
The four techniques—**instruction substitution**, **register renaming**, **control‑flow flattening with opaque predicates**, and **dead‑code insertion**—are widely employed by malware writers to create *polymorphic* variants.  Each changes the static appearance of the code without altering its runtime semantics, thereby hindering signature‑based detection and static analysis tools.
