# Question B – Polymorphism Techniques

In the context of malware, *polymorphism* refers to the ability of a malicious program to change its binary representation on each infection or execution while preserving the original functionality.  The purpose is to hinder static detection (signatures, hash‑based whitelisting) and to increase the work required for analysts.  Below are four widely‑used techniques, each accompanied by a concise code illustration that demonstrates how the transformation leaves the observable behaviour unchanged.

---

## 1. Instruction Substitution (Opcode Replacement)

**Idea.**  Replace an instruction with a different sequence that produces the same architectural effect.  This works because many CPU instructions are *semantic equivalents*; the assembler can emit several encodings that achieve the same result.

**Why it preserves functionality.**  As long as the generated machine code results in identical register and flag states, the surrounding program logic observes no difference.

**Example (x86‑64 – Linux).**

Original fragment (adds `5` to `eax`):
```asm
    mov  eax, 10        ; eax = 10
    add  eax, 5         ; eax = eax + 5
```
Substituted fragment using `lea` (load‑effective‑address) which performs the same arithmetic without affecting the flags:
```asm
    mov  eax, 10
    lea  eax, [eax+5]   ; same result as `add eax,5`
```
Both versions leave `eax` equal to `15`.  A static scanner that looks for the byte pattern of `add eax,5` will miss the polymorphic variant.

---

## 2. Register Swapping (Register Renaming)

**Idea.**  Exchange the logical role of registers throughout the function, inserting the necessary `xchg` or `mov` instructions at function entry/exit so that the original register‑level algorithm is unchanged.

**Why it preserves functionality.**  The CPU architecture provides a set of general‑purpose registers that are interchangeable; moving the logical values from one register to another does not alter the algorithm as long as the mapping is consistent.

**Example (C‑like pseudocode → assembly).**

Original code (uses `eax` and `ebx`):
```c
int add(int a, int b) { return a + b; }
```
Compiled (simplified):
```asm
    mov  eax, edi   ; a -> eax
    mov  ebx, esi   ; b -> ebx
    add  eax, ebx   ; result in eax
    ret
```
Polymorphic variant swaps the registers (`eax`↔`edx`):
```asm
    mov  edx, edi   ; a -> edx
    mov  ecx, esi   ; b -> ecx
    add  edx, ecx   ; result in edx
    mov  eax, edx   ; move result to expected return register
    ret
```
The logical computation is unchanged; only the register allocation differs, confusing signature‑based detection.

---

## 3. Control‑Flow Flattening

**Idea.**  Replace a conventional linear control flow (structured `if/else`, loops) with a dispatcher loop that selects the next basic block via a jump table.  The original semantics are encoded as a state machine.

**Why it preserves functionality.**  The dispatcher executes the same basic blocks in the same order (or equivalent order) as the original program, but the layout of the code and the branch targets become opaque to static analysis.

**Example (C‑like).**

Original function (simple `if/else`):
```c
int foo(int x) {
    if (x > 0) return 1; else return -1;
}
```
Flattened version (pseudo‑ASM):
```asm
    ; rdi contains x, rax will hold the result
    mov  rbx, 0          ; state = 0 (entry)
flatten_loop:
    cmp  rbx, 0
    je   state0
    cmp  rbx, 1
    je   state1
    jmp  end

state0:                     ; entry block
    cmp  rdi, 0
    jg   set_state1
    mov  rax, -1
    mov  rbx, 2          ; go to end
    jmp  flatten_loop

set_state1:
    mov  rbx, 1          ; go to state1
    jmp  flatten_loop

state1:                     ; positive branch
    mov  rax, 1
    mov  rbx, 2          ; go to end
    jmp  flatten_loop

end:
    ret
```
The logical outcome (`1` when `x>0`, otherwise `-1`) is unchanged, yet the straight‑line `if/else` has been replaced by a state‑machine dispatcher, which defeats pattern‑matching signatures.

---

## 4. Junk/Dead Code Insertion

**Idea.**  Insert instructions or whole code blocks that have no effect on the program state (e.g., `nop`, arithmetic on a register that is later overwritten, or calls to benign functions whose return value is discarded).

**Why it preserves functionality.**  By design the inserted code does not modify any registers, memory locations, or flags that are later observed.  It merely expands the binary, altering its hash and byte patterns.

**Example (x86‑64).**

Original snippet (prints “Hello”):
```c
write(1, "Hello", 5);
```
Compiled (simplified):
```asm
    mov  rax, 1          ; sys_write
    mov  rdi, 1          ; fd = stdout
    lea  rsi, [rel msg]
    mov  rdx, 5
    syscall
    ret
msg: .ascii "Hello"
```
Polymorphic version inserts dead code before the syscall:
```asm
    mov  rax, 1
    mov  rdi, 1
    lea  rsi, [rel msg]
    mov  rdx, 5
    ; ---- dead code start ----
    xor  rcx, rcx        ; rcx = 0 (unused)
    add  rcx, 1234       ; meaningless arithmetic
    mov  r8, rcx         ; clobber r8, later restored
    xor  r8, r8          ; restore r8 to 0 (original value unknown but not used)
    ; ---- dead code end ----
    syscall
    ret
msg: .ascii "Hello"
```
The additional instructions leave all registers that the syscall cares about (`rax`, `rdi`, `rsi`, `rdx`) unchanged, so the observable behaviour is identical.

---

## Summary Table

| Technique                | Core principle                                   | Typical static‑analysis impact |
|--------------------------|--------------------------------------------------|--------------------------------|
| Instruction substitution | Replace an opcode with a semantically‑equal one | Breaks byte‑signature matching |
| Register swapping        | Consistently rename registers throughout code   | Invalidates register‑specific heuristics |
| Control‑flow flattening | Encode control flow as a dispatcher state machine| Obscures structured control‑flow graphs |
| Junk/dead code insertion | Add non‑functional instructions or blocks        | Alters hashes, increases entropy |

These four techniques are commonly combined in a *metamorphic* engine, yielding a new binary on each infection while preserving the malicious payload’s semantics.
