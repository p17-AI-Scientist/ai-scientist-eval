# Question B – Polymorphism Techniques (4 points)

Below are **four distinct techniques** that malware authors use to mutate the binary/code of their payload while preserving its original behaviour.  For each technique a short code snippet demonstrates the transformation, followed by a concise justification of functional equivalence and the security‑relevant impact.

---

## 1. Instruction Substitution / Equivalent Opcodes

**Description** – Many processor instructions have multiple encodings that achieve the same effect.  By randomly choosing among these *equivalent opcodes* the exact byte‑pattern of the binary changes, but the logical operation remains identical.

**Example (x86‑64 AT&T syntax)**
```asm
; Original code – move the value in RAX to RBX
    mov    %rax, %rbx

; Substituted version – use XCHG with a dummy register (RCX) then restore
    xchg   %rax, %rcx      # swap RAX and RCX
    xchg   %rcx, %rbx      # move original RAX (now in RCX) to RBX
    xchg   %rax, %rcx      # restore RCX to its original value
```
Both sequences copy the contents of **RAX** into **RBX**; the extra exchanges only shuffle a temporary register that is restored to its original value, leaving the program state unchanged.

**Reasoning** – The CPU executes the same logical operation (copy) regardless of which equivalent instruction sequence is used.  Signature‑based scanners that rely on a fixed byte pattern will miss the transformed version, while dynamic analysis still observes the same side‑effects.

---

## 2. Register (or Variable) Renaming

**Description** – Local variables or registers that are not externally visible can be renamed arbitrarily.  The compiler or a manual rewrite replaces every occurrence of a register/variable with another, updating all references consistently.

**Example (C)**
```c
/* Original */
int encrypt(int key, int data) {
    int result = data ^ key;
    return result;
}

/* Renamed version */
int encrypt(int key, int data) {
    int tmp = data ^ key;   // "result" renamed to "tmp"
    return tmp;
}
```
The function’s observable behaviour (returning `data XOR key`) is unchanged; only the internal identifier is different.

**Reasoning** – Register/variable names are not part of the executable's runtime semantics; they affect only the static representation.  Renaming defeats simple pattern‑matching or heuristics that look for specific identifier names in source‑level dumps or decompiled code, while the compiled binary’s logic stays the same.

---

## 3. Basic‑Block Reordering with Jump Relocation

**Description** – A program can be broken into *basic blocks* (straight‑line code with a single entry and exit).  By permuting the order of these blocks and adjusting the control‑flow jumps, the overall control flow graph is unchanged, but the linear layout differs.

**Example (pseudo‑assembly)**
```asm
; Original layout
L1:    mov   %eax, %ebx
       cmp   %eax, %ecx
       jne   L2
L2:    add   $1, %eax
       ret

; Reordered layout (L2 placed before L1)
L2:    add   $1, %eax
       ret
L1:    mov   %eax, %ebx
       cmp   %eax, %ecx
       jne   L2   ; jump target address updated to new location of L2
```
Both versions perform the same operations; only the ordering of the blocks in the binary changes, and the conditional jump is retargeted accordingly.

**Reasoning** – The control‑flow graph (CFG) is invariant under block permutation, so program semantics are preserved.  Linear‑address‑based signatures (e.g., YARA byte‑patterns) will differ, increasing polymorphic diversity.  Dynamic analysis still traverses the same logical paths.

---

## 4. Encryption / Decryption Stub (Polymorphic Engine)

**Description** – The payload is stored encrypted and a small stub decrypts it at runtime.  Each new instance generates a fresh encryption key and possibly varies the stub’s instruction ordering, yielding a distinct binary while the decrypted payload is identical.

**Example (C‑like pseudocode)**
```c
/* Encryption key generated per build */
static const uint8_t KEY = 0x5A;   // varies each compilation

/* Encrypted payload (example: "Hello") */
static const uint8_t enc[] = { 0x39, 0x3F, 0x33, 0x31, 0x3E };

void run_payload(void) {
    uint8_t buf[5];
    for (int i = 0; i < 5; ++i)
        buf[i] = enc[i] ^ KEY;          // decryption loop (stub)
    /* buf now contains "Hello" and is executed/jumped to */
    ((void(*)())buf)();
}
```
If the key changes (e.g., `0x5A` → `0x73`) and the encrypted bytes are recomputed, the on‑disk binary differs completely while the decrypted code (`"Hello"`) remains unchanged.

**Reasoning** – The runtime behaviour depends solely on the decrypted payload, which is constant.  The surrounding stub can be obfuscated (e.g., instruction substitution, dead‑code insertion) to increase variability.  Signature‑based detection that scans for the plaintext payload fails because the payload never appears in clear text on disk.

---

## Summary Table
| Technique | What changes | Why functionality stays the same |
|-----------|--------------|-----------------------------------|
| Instruction substitution | Opcode bytes | All chosen opcodes are semantically equivalent. |
| Register/variable renaming | Symbol names / register allocation | Registers are internal; renaming does not affect observable state. |
| Basic‑block reordering | Linear layout & jump offsets | CFG unchanged → same logical flow. |
| Encryption with stub | Entire payload encrypted, key varies | Decryption at runtime yields identical code. |

These four techniques together provide a solid foundation for *polymorphic* or *metamorphic* malware, allowing the author to generate many distinct binaries that evade static detection while preserving the malicious functionality.
