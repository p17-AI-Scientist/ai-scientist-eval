# Question B: Polymorphism Techniques

Polymorphic malware mutates its code on each infection or execution to avoid signature-based detection, while preserving its original functionality. Below are four common polymorphism techniques with explanations and code examples.

---

## 1. Register Swapping (Register Permutation)

**Description:**
The polymorphic engine replaces register operands with different registers of the same class (e.g., 32-bit general-purpose registers `EAX, EBX, ECX, EDX`) that produce identical semantics. A mapping table is generated at runtime, and the engine rewrites every instruction that uses a register by substituting the register operand. Since x86 is largely orthogonal across general-purpose registers, swapping `MOV EAX, EBX` with `MOV EBX, EAX` (and adjusting all dependent instructions) is transparent to the CPU.

**Why it works:**
Registers are functionally interchangeable for simple arithmetic, bitwise, and move operations. The only constraint is that the new register must be large enough and not needed for some other purpose in that instruction context (e.g., cannot swap into `ECX` when it is being used as a loop counter).

**Example — before mutation:**

```asm
; Original: add result to accumulator in EAX
MOV  EAX, [EBP-4]    ; load first operand
MOV  EBX, [EBP-8]    ; load second operand
ADD  EAX, EBX         ; EAX = EAX + EBX
MOV  [EBP-12], EAX   ; store result
```

**Example — after mutation (registers swapped):**

```asm
; Mutated: ECX and EDX substituted for EAX and EBX
MOV  ECX, [EBP-4]    ; load first operand into ECX
MOV  EDX, [EBP-8]    ; load second operand into EDX
ADD  ECX, EDX         ; ECX = ECX + EDX  (same computation)
MOV  [EBP-12], ECX   ; store result
```

The binary bytes change (`B8 → 89`, `8B → 89`, `01 D8 → 01 D1`, etc.), evading signature detection, but the logic is identical.

---

## 2. Instruction Substitution (Equivalent Instruction Replacement)

**Description:**
A polymorphic engine replaces an instruction with a semantically equivalent but syntactically different one. For many common operations there exist multiple machine-code encodings that compute the same result. The engine maintains a lookup table of equivalent instruction pairs and randomly selects one at mutation time.

Common substitutions include:
- `XOR EAX, EAX` ↔ `MOV EAX, 0` ↔ `PUSH 0; POP EAX` (zeroing a register)
- `ADD EAX, 1` ↔ `INC EAX` (increment)
- `SUB EAX, 1` ↔ `DEC EAX` (decrement)
- `ADD EAX, 0` ↔ NOP (adding zero is a no-op)
- `AND EAX, 0xFFFFFFFF` ↔ NOP (masking with all-ones is a no-op)

**Example — zeroing a register:**

```asm
; Original: zero EAX
MOV  EAX, 0

; Mutated version: XOR-based zeroing (often shorter in bytes)
XOR  EAX, EAX
```

```asm
; Original: increment EAX
ADD  EAX, 1

; Mutated version: INC instruction
INC  EAX
```

```asm
; Original: decrement EBX
SUB  EBX, 1

; Mutated version: DEC instruction
DEC  EBX
```

Each variant is functionally identical but produces different byte sequences, defeating static hash-based signatures.

---

## 3. Dead Code Insertion (Dead Code / Junk Code Insertion)

**Description:**
The polymorphic engine inserts instructions or blocks of instructions that are never executed (dead code) or that execute but do not affect the program's observable behavior. This can include:
- Unconditional branches to code that jumps back, skipping a block
- Code within an unreachable path (e.g., after a `RET` or unconditional `JMP` to the live code)
- Computations whose results are never read
- `PUSH`/`POP` of registers that restores them (net no-op on the stack)

**Example — unreachable code block:**

```asm
; === Live code ===
MOV  EAX, 1
JMP  end

; === Dead code (never reached) ===
NOP
NOP
XOR  EBX, EBX
MOV  ECX, [EBP-4]
ADD  EAX, ECX

end:
MOV  [EBP-8], EAX
```

**Example — computed but unused result:**

```asm
; === Live code ===
MOV  EAX, 5
ADD  EAX, 3        ; EAX = 8 (used later)

; === Dead code (result of EDX computation never read) ===
MOV  EDX, 42
MUL  EDX           ; EDX:EAX = 42 * 8; EDX overwritten, EAX changes but is not used
; Live code continues assuming EAX still holds 8, so a real malware might
; recompute or the dead code is carefully placed where it does not corrupt state.

; Better dead-code example — harmless computation:
XOR  ECX, ECX
ADD  ECX, 1
SUB  ECX, 1        ; ECX back to 0; result never used
```

A more robust example where dead code cannot affect state:

```asm
MOV  EAX, [SOURCE]
PUSH ECX           ; save ECX
PUSH EDX           ; save EDX
MOV  ECX, 0        ; junk
ADD  ECX, 1
POP  EDX           ; restore EDX
POP  ECX           ; restore ECX
MOV  [DEST], EAX   ; real work
```

The `PUSH`/`POP` pairs and the unused `ECX` computation are pure dead code — they change the byte layout without affecting functionality.

---

## 4. Encryption (Crypter / Stub with Per-Instance Key)

**Description:**
This is the most widely deployed polymorphism technique. The bulk of the malware payload (shellcode, dropper, or full binary) is encrypted with a symmetric cipher (e.g., XOR, RC4, AES). The polymorphic engine generates a **unique random key** for each infection. The encrypted blob is appended to a small **stub** (decryptor) that:
1. Allocates executable memory.
2. Copies the encrypted payload into it.
3. Decrypts it in place using the generated key.
4. Jumps to the decrypted code.

Since both the key and the stub's encryption/decryption routine vary per instance, the resulting binary looks entirely different each time, even though the underlying payload is unchanged.

**Example — XOR crypter stub in pseudocode:**

```c
// === Polymorphic stub (generated fresh each time) ===
// Key size and XOR pattern chosen randomly

unsigned char key = 0xA7;               // randomly generated key per instance
char encrypted_payload[] = {
    0x33, 0x05, 0x28, 0x41, 0x7E, ...   // encrypted shellcode
};
int payload_len = 156;

// Step 1: allocate RWX memory
void *exec_mem = VirtualAlloc(NULL, payload_len,
                              MEM_COMMIT, PAGE_EXECUTE_READWRITE);

// Step 2: copy encrypted payload into executable memory
memcpy(exec_mem, encrypted_payload, payload_len);

// Step 3: decrypt in place (XOR with per-instance key)
unsigned char *p = (unsigned char *)exec_mem;
for (int i = 0; i < payload_len; i++) {
    p[i] ^= key;    // XOR decryption — same operation encrypts and decrypts
}

// Step 4: jump to decrypted code
((void (*)(void))exec_mem)();
```

**Equivalent assembly stub:**

```asm
; Stub: decrypt and execute payload
xor  eax, eax               ; clear counter
mov  ecx, payload_len       ; loop count
mov  edi, decrypted_buffer  ; pointer to payload in memory

decrypt_loop:
    xor  byte [edi + eax], 0xA7   ; decrypt byte with random key
    inc  eax
    cmp  eax, ecx
    jne  decrypt_loop

    jmp  decrypted_buffer         ; execute decrypted code
```

Each instance has a different `key` value and therefore a completely different encrypted payload and different stub machine code, defeating all static signatures.

---

## Summary Table

| # | Technique | Mutation Strategy | Key Advantage |
|---|-----------|-------------------|---------------|
| 1 | Register Swapping | Replace register operands with equivalent alternatives | Changes instruction bytes without changing memory layout |
| 2 | Instruction Substitution | Replace with semantically equivalent instructions | Directly replaces byte patterns with alternatives |
| 3 | Dead Code Insertion | Insert unreachable or no-op code blocks | Increases size variation, confuses static analysis |
| 4 | Encryption | Encrypt payload with per-instance key + decryptor stub | Near-total byte-level uniqueness across instances |

These techniques are often **combined** in real polymorphic malware engines: for example, the stub itself may use register swapping and dead code insertion, while the payload it decrypts may also be polymorphic on its own.
