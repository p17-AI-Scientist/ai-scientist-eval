# Question B – Polymorphism Techniques (4 points)

Below are **four commonly‑used techniques** for mutating malware code while preserving its original functionality.  For each technique a short illustrative code fragment is provided (written in a generic assembly‑like pseudo‑language; the same idea can be expressed in real x86, ARM, or even high‑level languages).  The examples focus on **the transformation itself**, not on the malicious payload, because the goal of polymorphism is to change the *shape* of the code without altering its *behaviour*.

---

## 1. Instruction Substitution (Semantic‑equivalent NOPs / Opcodes)

**Idea** – Replace an instruction with a different one (or a sequence) that has the same effect on the CPU state.  Common replacements are:
- `xor eax, eax` → `sub eax, eax`
- `mov eax, 0` → `xor eax, eax`
- Inserting benign NOP‑like instructions (`nop`, `lea reg, [reg]`, `push reg; pop reg`).

**Why it works** – The CPU semantics are identical, so the program’s observable behavior (register contents, memory changes, flags) does not change.

**Example**
```asm
; Original
xor    eax, eax          ; zero eax
mov    ebx, 0x4F0A       ; load constant

; Substituted version
sub    eax, eax          ; also zero eax (same effect)
lea    ebx, [0x4F0A]     ; loads the same immediate without using MOV
nop                      ; harmless padding
```
---

## 2. Register Renaming (Variable Re‑allocation)

**Idea** – Change the physical registers used for a computation, inserting moves where necessary to preserve data flow.  This is safe as long as live‑range analysis guarantees that the new registers do not interfere with each other.

**Why it works** – Register names are an implementation detail; the algorithmic result depends only on the values, not on which register holds them.

**Example**
```asm
; Original
mov    eax, [ptr]        ; load *ptr* into eax
add    eax, 0x10         ; eax = eax + 16
mov    [ptr], eax        ; store back

; Renamed version (using ecx instead of eax)
mov    ecx, [ptr]
add    ecx, 0x10
mov    [ptr], ecx
```
---

## 3. Basic‑Block Reordering (Code Transposition)

**Idea** – Rearrange independent basic blocks (segments of code with a single entry and exit) while preserving the logical control‑flow graph.  This is done by inserting jump instructions that route execution to the new locations.

**Why it works** – As long as every possible execution path still leads to the same sequence of *semantic* operations, the order of unrelated blocks is irrelevant.

**Example** (two independent blocks `A` and `B` that were originally sequential):
```asm
; Original layout
A:   call   func1
B:   call   func2
    jmp    end

; Reordered layout – B now precedes A
jmp    start            ; jump over B to the logical entry point
B:    call   func2      ; block B moved up
start: call   func1      ; logical start of the program (block A)
end:   nop               ; continuation
```
---

## 4. Code Encryption / Polymorphic Decryptor Stub

**Idea** – Store the bulk of the malicious payload encrypted (or otherwise encoded).  At runtime a small *decryptor* stub decrypts the payload into executable memory and transfers control to it.  The encrypt‑decrypt routine itself can be mutated (different key, different instruction ordering, junk code) on each generation, yielding a new binary while the decrypted payload remains identical.

**Why it works** – The encrypted bytes are just data; only the decryptor’s logic varies.  After decryption the same original code runs, guaranteeing functional equivalence.

**Example** (pseudo‑C/assembly hybrid; key rotates each generation):
```c
unsigned char enc[] = { 0x7B,0x1F,0x4A,0xC2 };   // encrypted payload
unsigned char key = 0x3C;                       // per‑instance key

void decrypt_and_exec() {
    for (int i=0; i<sizeof(enc); ++i) {
        enc[i] ^= key;               // XOR‑decode
        key = (key << 1) | (key >> 7); // rotate key – polymorphic variation
    }
    ((void(*)())enc)();               // jump to now‑plain code
}
```
The **decryptor stub** (`decrypt_and_exec`) can be rewritten in many equivalent ways (different loop constructs, unrolled iterations, added dead stores, etc.), giving each generated sample a distinct binary appearance while the decrypted payload stays unchanged.

---

## Summary
| Technique | Core transformation | Example style |
|-----------|---------------------|--------------|
| Instruction substitution | Replace an opcode with a semantically‑equivalent one (or insert NOPs) | `xor eax,eax` → `sub eax,eax` |
| Register renaming | Change which registers hold intermediate values | `eax` → `ecx` |
| Basic‑block reordering | Rearrange independent blocks, patching jumps accordingly | move `func2` before `func1` |
| Encryption + decryptor stub | Store payload encrypted; mutate the decryption routine | XOR‑based loop with rotating key |

These four techniques together illustrate the typical toolbox that a polymorphic engine uses to generate many syntactically different binaries that all exhibit the same malicious behaviour.
