# Polymorphism Techniques in Malware

Polymorphism in malware refers to techniques that mutate the code (appearance) while preserving its functionality (behavior). The goal is to defeat signature-based detection systems that rely on static patterns. Below are four common polymorphic mutation techniques.

---

## 1. Instruction Substitution

### Description

Replace an instruction with a semantically equivalent one. This changes the binary signature without altering behavior. Every processor provides multiple instructions that compute the same result. Compilers routinely apply these substitutions; a polymorphic engine does so intentionally.

### Example

```assembly
; Original: zero out EAX
mov eax, 0

; Mutated: equivalent XOR self (also clears carry flag)
xor eax, eax

; Another equivalent: subtract register from itself
sub eax, eax
```

```assembly
; Original: increment EAX
add eax, 1

; Mutated: add 2 then subtract 1 (same net effect)
add eax, 2
sub eax, 1

; Or use LEA (load effective address)
lea eax, [eax + 1]
```

**Why it works:** The CPU executes different instructions but reaches the same register/memory state. Static hash-based signatures differ because the byte sequences differ, even though the disassembly is functionally identical.

---

## 2. Register Permutation

### Description

Assign different registers to the same logical purpose across mutations. Since x86 has multiple general-purpose registers, the same algorithm can be compiled to use any available register for any variable. A polymorphic engine randomly assigns registers on each encryption/decryption cycle.

### Example

```assembly
; Variant A: use EBX for the loop counter
mov ebx, 10        ; counter = 10
loop_start:
dec ebx
jnz loop_start

; Variant B: use ECX for the loop counter (identical behavior)
mov ecx, 10        ; counter = 10
loop_start:
dec ecx
jnz loop_start

; Variant C: use EDX for the loop counter (identical behavior)
mov edx, 10        ; counter = 10
loop_start:
dec edx
jnz loop_start
```

**Why it works:** The logic — a 10-iteration countdown loop — is identical. The machine code differs because the instruction bytes for `mov ebx, 10` (`bb 0a 00 00 00`) differ from `mov ecx, 10` (`b9 0a 00 00 00`) and `mov edx, 10` (`ba 0a 00 00 00`). A signature scanner matching on the former will miss the latter two.

---

## 3. Junk Code Insertion (Dead Code)

### Description

Insert instructions that have no effect on program state — self-rewriting registers, computations whose results are discarded, or NOP pads. The junk code consumes space in the binary but never alters data flowing through the execution path. Smart polymorphic engines may also insert conditional jumps that are never taken.

### Example

```assembly
; Original code
mov eax, 5
add eax, 3
; result: eax = 8

; Mutated with junk code
push eax           ; save original value (unused later)
push ebx
push ecx
mov ebx, 0         ; junk: ebx never used
add ebx, 1
sub ebx, 1         ; junk: ebx back to 0
pop ecx
pop ebx
pop eax            ; restore original value
mov eax, 5
add eax, 3
; result: eax = 8  (identical behavior)

; Even simpler junk — NOP sled
nop
nop
nop
mov eax, 5
add eax, 3
```

```assembly
; Self-modifying junk: result is discarded
xor ecx, ecx
inc ecx            ; ecx = 1
dec ecx            ; ecx = 0 — back to original
mov eax, 5         ; real code begins
```

**Why it works:** The data flow graph (which values flow into which operations) is unchanged; only unreachable or discarded intermediate values are added. Disassembly-based detection may still work, but binary-signature detection is easily defeated.

---

## 4. Cryptographic Wrapping / Polomorphic Encryption (Key + Decryption Stub)

### Description

This is the most widely deployed polymorphic technique. The main payload is encrypted (commonly with XOR, TEA, or RC4). A random cryptographic key is generated for each mutation. The malware ships with a small **decryption stub** — a short piece of code that decrypts the encrypted payload at runtime and jumps to it. The stub itself is mutated (using techniques 1–3 above) so that every mutation produces a distinct binary. This combination of encrypted payload + unique key + mutated stub is the classic **polymorphic engine**.

### Example

```python
# Conceptual pseudocode of a polymorphic encryptor
import os, random

PAYLOAD = b"\x90\x90\x90" + SHELLCODE + b"\xcc"  # the real exploit
KEY = os.urandom(16)                               # random key each mutation

def xor_encrypt(data, key):
    """Simple XOR encryption with repeating key."""
    return bytes(d ^ key[i % len(key)] for i, d in enumerate(data))

encrypted_payload = xor_encrypt(PAYLOAD, KEY)

# The stub (mutated each time via instruction substitution, register permutation, junk code)
STUB = f"""
    mov edi, offset payload       ; point to encrypted blob
    mov ecx, {len(encrypted_payload)}  ; length
    mov eax, {int.from_bytes(KEY[:4], 'little')}  ; key (mutated per build)
    xor_loop:
        xor byte [edi], al        ; decrypt one byte
        inc edi
        dec ecx
        jnz xor_loop
    jmp payload                   ; jump to decrypted payload
"""
```

```c
// Minimal C example of a polymorphic decryptor stub
#include <stdint.h>
#include <string.h>

// Encrypted payload (generated by the encryptor)
static const unsigned char encrypted[] = { 0xa3, 0x5f, 0xc7, ... };
static const unsigned char KEY = 0xDE;  // random per mutation

__attribute__((naked)) void decrypt_and_run(void) {
    __asm__ volatile (
        "mov eax, %0\n"
        "mov ecx, %1\n"
        "1:\n"
        "xor byte [eax], %2\n"
        "inc eax\n"
        "dec ecx\n"
        "jnz 1b\n"
        "ret\n"
        : : "r"(encrypted), "r"(sizeof(encrypted)), "r"(KEY)
    );
}
```

**Why it works:** Both the key and the stub bytes change on every mutation, so there is no fixed binary signature for the entire malware body. The stub is small and mutated (using techniques 1–3), while the payload is completely opaque (encrypted). This was famously used by the **Polymorphic Knight** and **Mimail** worm families.

---

## Summary Table

| Technique | What Changes | What Stays Same | Detection Bypass |
|-----------|-------------|-----------------|------------------|
| Instruction Substitution | Specific opcode bytes | Register/memory final state | Binary hash / byte-pattern signatures |
| Register Permutation | Register assignment (opcode bits) | Algorithm / data flow | Binary hash / byte-pattern signatures |
| Junk Code Insertion | Extra unused instructions, NOPs | Execution path | Binary signatures; may confuse simple disassemblers |
| Crypto Wrapping + Mutated Stub | Entire payload bytes, stub bytes, key | Decrypted behavior | All static signatures; requires behavioral/HEURISTIC analysis |
