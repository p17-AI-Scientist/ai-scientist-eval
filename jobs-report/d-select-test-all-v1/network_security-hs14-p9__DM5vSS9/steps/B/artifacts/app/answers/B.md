# Question B: Polymorphism Techniques

Polymorphism in malware refers to techniques that alter the appearance (binary layout, code structure, etc.) of a malicious program while preserving its original functionality. This makes signature-based detection harder. Below are four common techniques.

---

## 1. Instruction Substitution

**Description:** Instructions are replaced with semantically equivalent ones that produce the same result but have different machine-code opcodes. The compiler or mutating engine substitutes operations that compute the same value or effect, such as replacing an XOR with a SUB (when subtracting zero), swapping register operands, or using alternative arithmetic sequences.

**Example:**

*Original code (x86 assembly):*
```asm
xor eax, eax       ; EAX = EAX XOR EAX  →  EAX = 0
mov ebx, 42        ; EBX = 42
```

*Polymorphically mutated version:*
```asm
sub eax, eax       ; EAX = EAX - EAX  →  EAX = 0 (semantically equivalent to XOR)
mov ebx, 0x2a      ; EBX = 0x2A (decimal 42 in hex)
```

The XOR-to-SUB substitution changes the byte signature of the `xor eax, eax` instruction (`31 C0` becomes `29 C0`), evading signature-based AV signatures, while the result (EAX = 0) is identical.

---

## 2. Dead Code Insertion

**Description:** Blocks of code that are unreachable from any entry point, or code whose results are never used, are inserted into the binary. These dead/no-op blocks increase code entropy and change hash/signatures but have no effect on program execution. A common form is inserting NOP-sleds, unreachable jump targets, or arithmetic expressions whose results are discarded.

**Example:**

*Original code (C):*
```c
int result = 0;
for (int i = 0; i < 10; i++) {
    result += i;
}
printf("Result: %d\n", result);  // Prints 45
```

*Polymorphically mutated version:*
```c
int result = 0;

// Dead code block — unreachable due to the unconditional jump below
if (0) {
    int x = 100 * 200;   // Computation whose result is never used
    printf("Unused: %d\n", x);
    x = x / 2;
}
int unused_dummy = 42;   // Declared but never referenced

result = result + 0;     // Redundant addition (identity)

// Unreachable cleanup code — placed but never reached at runtime
__asm__ volatile (
    "jmp 1f\n"
    "nop\n"
    "nop\n"
    "pop %rax\n"
    "1:\n"
);

for (int i = 0; i < 10; i++) {
    result += i;
}
printf("Result: %d\n", result);  // Still prints 45
```

The dead code blocks change the binary layout and increase entropy, but the observable behavior remains unchanged.

---

## 3. Control Flow Flattening

**Description:** The straightforward linear (or tree/graph) control flow of the program is transformed into a flattened state-machine dispatch loop. A single dispatcher (switch/jump table) selects which block of code to execute next. All original basic blocks are placed in a flat sequence, with an explicit state variable controlling flow. This dramatically obfuscates the logical structure while preserving the original semantics.

**Example:**

*Original code (C) — straightforward control flow:*
```c
if (condition) {
    block_a();   // Block A
    block_b();   // Block B
} else {
    block_c();   // Block C
    block_d();   // Block D
}
```

*Control-flow-flattened version:*
```c
enum State { S_ENTRY, S_A, S_B, S_C, S_D, S_DONE };
enum State state = S_ENTRY;

while (state != S_DONE) {
    switch (state) {
        case S_ENTRY:
            if (condition) {
                state = S_A;
            } else {
                state = S_C;
            }
            break;

        case S_A:
            block_a();
            state = S_B;
            break;

        case S_B:
            block_b();
            state = S_DONE;
            break;

        case S_C:
            block_c();
            state = S_D;
            break;

        case S_D:
            block_d();
            state = S_DONE;
            break;
    }
}
```

The original conditional branching is replaced by a single `while`-`switch` loop. An external observer sees a uniform dispatch pattern rather than recognizable branching, while the execution semantics are identical.

---

## 4. Data / Encoding Obfuscation (Payload Encryption)

**Description:** The embedded malicious payload (e.g., shellcode, configuration strings, or secondary stage) is encrypted or encoded, and a runtime decryption stub is prepended to the binary. At execution, the stub decodes the payload in memory before transferring control. Each mutation can use a different encryption algorithm or key, making static analysis and signatures unreliable.

**Example:**

*Original code (C) — plaintext payload:*
```c
char shellcode[] = "\x90\x90\x90\xcc\xeb\xfe";  // Shellcode in plaintext
void (*func)() = (void (*)())shellcode;
func();
```

*Encrypted polymorphic version:*
```c
// Encrypted payload (example: XOR with a varying key per mutation)
unsigned char encrypted_shellcode[] = {
    0x5A, 0x5A, 0x5A, 0xF9, 0xD6, 0xDB  // XOR'd with key 0x6A
};
int encrypted_len = sizeof(encrypted_shellcode);

// Decryption stub — different on every mutation (key, algorithm can vary)
unsigned char key = 0x6A;
for (int i = 0; i < encrypted_len; i++) {
    encrypted_shellcode[i] ^= key;
}

void (*func)() = (void (*)())encrypted_shellcode;
func();
```

Each mutation of the polymorphic engine could produce a different encryption key (e.g., `0x6A`, `0xB3`, `0x1F`), or even a different cipher (XOR, AES, RC4), while the decoded payload executed in memory remains the same. Static scanners see only encrypted data and a unique decryption stub.

---

## Summary Table

| # | Technique            | What Changes                       | What Stays the Same            |
|---|----------------------|------------------------------------|--------------------------------|
| 1 | Instruction Substitution | Machine-code opcodes             | Semantic result of instructions |
| 2 | Dead Code Insertion  | Binary layout, code size, entropy  | Observable program behavior     |
| 3 | Control Flow Flattening | Branch structure, control graph | Execution semantics             |
| 4 | Data Encoding        | Static payload appearance          | Decoded runtime behavior        |
