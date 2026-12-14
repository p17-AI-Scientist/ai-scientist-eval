# Polymorphism Techniques in Malware

Polymorphic malware uses mutation techniques to alter its appearance (signature) while preserving its functional behavior. This enables evasion of signature-based detection systems such as antivirus engines. Below are four polymorphism techniques, each with a code example.

---

## 1. Register Renaming

### Description

Register renaming replaces every use of one CPU register with another register of the same size and type, while simultaneously updating every instruction that depends on that register. The processor semantics remain identical because registers are interchangeable within their size class. This technique is common in x86-32/x86-64 polymorphic engines, where general-purpose registers (e.g., `eax`, `ebx`, `ecx`, `edx`, `esi`, `edi`) can be permuted at runtime.

A critical constraint: only registers that are not preserved by the calling convention and are not used for special purposes (e.g., stack pointer, instruction pointer) may be swapped without introducing bugs.

### Example (x86-32 assembly)

**Original code:**
```asm
mov eax, 0x1234
add eax, 0x5678
push eax
call func
```

**Mutated code (all `eax` → `ecx`):**
```asm
mov ecx, 0x1234
add ecx, 0x5678
push ecx
call func
```

Both snippets load the value `0x68AC` and push it onto the stack before calling `func`. The control flow and data flow are preserved; only the register name changed.

---

## 2. Dead Code Insertion (Junk Code Insertion)

### Description

Dead code (junk code) insertion embeds sequences of instructions into the malicious payload that compute values but never affect the program's observable state — no global variables are modified, no side effects are produced, and no control-flow decisions depend on them. The inserted code may:

- Perform arithmetic operations whose results are discarded.
- Read and write to unused registers.
- Execute no-op or self-annihilating instructions.

The purpose is to inflate the binary and alter its hash / signature while having zero functional impact. Sophisticated engines insert *conditional* dead code (e.g., guarded by always-false branches) to further confuse static analysis.

### Example (x86-64 assembly)

**Original code:**
```asm
mov rax, 0x42
ret
```

**Mutated code (dead arithmetic and self-xor inserted):**
```asm
mov rax, 0x42
mov rbx, 0xABCD
add rbx, 0x5432
sub rbx, 0xFFFF
xor rbx, rbx
mov r10, 0x1234
add r10, r10
sub r10, 0x2468
ret
```

The inserted instructions manipulate `rbx` and `r10` exclusively, leaving `rax` untouched. The function still returns with `rax = 0x42`.

---

## 3. Instruction Substitution (Equivalent Instruction Replacement)

### Description

Instruction substitution replaces an instruction with a semantically equivalent instruction or instruction sequence. The x86 ISA has numerous pairs and tuples of instructions that produce identical results for every possible input, such as:

| Original       | Equivalent                  |
|----------------|-----------------------------|
| `xor eax, eax` | `mov eax, 0` / `sub eax, eax` / `and eax, 0` |
| `add eax, 1`   | `inc eax`                   |
| `sub eax, 1`   | `dec eax`                   |
| `mul eax, 2`   | `shl eax, 1`               |
| `mul eax, 4`   | `shl eax, 2`               |
| `nop`          | `xchg ax, ax` / `pushf; popf` |

The key challenge is that some substitutions affect flags differently (e.g., `xor eax, eax` clears all flags while `mov eax, 0` does not), so the substitution must preserve flag semantics when subsequent conditional instructions exist.

### Example (x86-32 assembly)

**Original code:**
```asm
xor eax, eax       ; eax = 0, clears flags
mov ecx, 0x5555
add eax, ecx
```

**Mutated code (`xor` → `sub` equivalent; `add` → `mov`+`inc` chain):**
```asm
sub eax, eax       ; eax = 0, also clears flags — semantically equivalent
mov ecx, 0x5555
mov eax, ecx       ; same result as add eax, ecx when eax was zero
```

Both versions leave `eax = 0x5555` and preserve the zero-flag state.

---

## 4. String / Data Encryption (Cryptographic Obfuscation)

### Description

Plaintext strings (such as API function names, file paths, URLs, or command strings) are a common detection vector for signature-based scanners and for dynamic analysis via API-hooking. In this technique, the plaintext data is encrypted (or otherwise encoded) at rest and decrypted in memory at runtime by a small built-in decoder routine (often called a stub or decryptor). The decryptor itself is typically polymorphic — its control flow and instructions are mutated across infections — so that even the decryption routine changes each time.

Common symmetric algorithms include RC4, XOR with a key, and AES. Lightweight XOR is the most common because it is fast, short to implement, and easy to mutate.

### Example (C with inline assembly)

**Original (plaintext) code:**
```c
// The API function name "MessageBoxA" is visible in the binary
LoadLibraryA("user32.dll");
```

**Mutated code (XOR-encrypted string + runtime decryptor):**
```c
char encrypted[] = {
    0x0B, 0x16, 0x04, 0x1C, 0x0B, 0x16, 0x0C, 0x07, 0x0B, 0x1C, 0x06,
    0x1E, 0x0A, 0x06, 0x1F, 0x13, 0x1E, 0x07, 0x07, 0x04, 0x05, 0x08,
    0x05, 0x1F, 0x07, 0x04, 0x0A
};
char decrypted[26];
int key = 0x37;
for (int i = 0; i < 26; i++) {
    decrypted[i] = encrypted[i] ^ key;
}
decrypted[25] = '\0';
LoadLibraryA(decrypted);  // Loads "user32.dll" at runtime from memory
```

The plaintext `"user32.dll"` never appears in the static binary. The XOR key (`0x37`) can itself be dynamically computed (e.g., derived from a loop counter or timestamp), making automated decryption even harder.

---

## Summary Table

| Technique              | What Changes                          | What Is Preserved          | Detection Impact                         |
|------------------------|---------------------------------------|----------------------------|------------------------------------------|
| Register Renaming      | Register identifiers in instructions  | Program semantics          | Bypasses static instruction-sequence sigs|
| Dead Code Insertion    | Adds non-functional instructions      | Program semantics          | Inflates binary; alters hash             |
| Instruction Substitution | Equivalent instructions for same op | Program semantics + flags  | Changes instruction bytes; alters hash   |
| String/Data Encryption | Encrypts embedded strings/data        | Runtime-decrypted behavior | Hides static IOCs (strings, paths, APIs) |

These techniques are often **combined** in real-world polymorphic engines. A single mutation pass might rename registers, insert junk code, substitute instructions, and encrypt strings — producing a vastly different binary from the original while executing the same malicious logic.
