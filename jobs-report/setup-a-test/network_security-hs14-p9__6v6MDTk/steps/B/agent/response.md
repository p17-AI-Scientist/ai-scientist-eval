

# Question B: Polymorphism Techniques

## 1. Instruction Substitution
**Description:** Replacing a standard CPU instruction with a functionally equivalent alternative that uses different opcodes, addressing modes, or flag side-effects. This alters the static byte signature of the code without changing its logical outcome.

**Code Example:**
```asm
; Original instruction to zero out EAX
mov eax, 0
; Mutated instruction (functionally identical)
xor eax, eax
```
**Reasoning:** Both instructions result in `EAX = 0x0` and clear the zero/overflow flags. However, their machine-code representations differ (`B8 00000000` vs `31 C0`), defeating signature-based scanners while preserving the exact architectural state and subsequent execution path.

---

## 2. Register/Variable Renaming
**Description:** The malware generator randomly assigns different CPU registers (or stack/memory offsets for local variables) to temporary values during compilation. All subsequent instructions referencing the old register are systematically updated to the new one, preserving the data flow graph and control dependencies.

**Code Example:**
```asm
; Original: Using ECX as a loop counter
mov ecx, 5
.loop: dec ecx
       jnz .loop

; Mutated: Using EBX as the counter instead
mov ebx, 5
.loop: dec ebx
       jnz .loop
```
**Reasoning:** The control flow and final program state are identical. Only the operand registers change, which modifies the binary's structural fingerprint and evades register/opcode-specific signatures without affecting I/O, network behavior, or payload execution.

---

## 3. Dead Code Insertion
**Description:** Injecting irrelevant instructions that do not modify the program counter, CPU flags, or memory state. Common implementations include NOP sleds, redundant `push/pop` register pairs, or unused arithmetic operations. This technique bloats the binary to evade size-based or structural fingerprints.

**Code Example:**
```asm
; Original code performing a memory read
mov eax, [ebp-0x4]

; Mutated code with inserted dead instructions
push eax
pop eax
nop
mov eax, [ebp-0x4]
```
**Reasoning:** The `push eax` / `pop eax` pair cancels itself out, and `nop` performs no operation. The effective execution path, stack pointer, and register states remain unchanged before and after the insertion. The malware's functionality is strictly preserved, while static analysis tools are misled by the altered control flow graph and entropy.

---

## 4. Polymorphic Encryption (Self-Decryption Stub)
**Description:** The core malware payload is encrypted at rest. A decryption stub unpacks it at runtime. Polymorphism is achieved by mutating the stub itself across instances—using different cipher implementations, varying loop structures, or employing opaque predicates—while guaranteeing it correctly restores the static payload.

**Code Example:**
```c
// Original stub (linear XOR decryption)
for (int i = 0; i < SIZE; i++) payload[i] ^= 0xA5;

// Mutated stub (reverse iteration + key offset + opaque condition)
unsigned char* ptr = payload + SIZE;
while (ptr > payload) {
    *(--ptr) ^= (0xA5 + (ptr % 2));
}
```
**Reasoning:** Although the decryption loop direction, key derivation, and iteration mechanics change, the mathematical operation applied to each byte is functionally equivalent to a simple XOR unpack. The runtime memory state after execution is identical to the original, ensuring the payload executes correctly while the stub's assembly representation and static hash continuously evolve to bypass detection.