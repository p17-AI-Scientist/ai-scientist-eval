# Question B: Polymorphism Techniques (4 points)

Polymorphic malware changes its code representation (its "mutated body") at each infection or execution while preserving the original functionality (the "mutator engine" and payload). Below are four common code-mutation techniques, each with a concise example.

---

## 1. Instruction Substitution (Equivalent Instruction Replacement)

**Description:**  
Replace an instruction with a semantically identical one that has a different machine-code encoding. This changes the binary signature without altering program behaviour. Substitutions include using different registers, arithmetic identities, or equivalent bitwise operations.

**Example (Python-like pseudocode):**

```python
# Original code — computes x = a + b + c
x = a + b + c

# Mutated version — same result, different instructions
x = (a + c) + b          # reorder operands
y = a ^ b ^ c ^ 0         # XOR-based trick (if applicable)
x = a - (-b - c)          # use subtraction + negation instead of addition
```

**In assembly, for example:**
```asm
; Original:
MOV  EAX, [a]
ADD  EAX, [b]

; Mutated (equivalent):
MOV  ECX, [b]
ADD  ECX, [a]
MOV  EAX, ECX
```

---

## 2. Control Flow Flattening (Control-Flow Transformation)

**Description:**  
Restructure linear or natural control flow into a flat, state-driven loop (often using a dispatcher/switchover variable). Every basic block is reachable, but a disassembler or analyst sees only a `while(true)` loop with a `switch` statement, obscuring the original execution order.

**Example:**

```python
# Original sequential code
def process(data):
    result = step_a(data)      # block 1
    result = step_b(result)    # block 2
    result = step_c(result)    # block 3
    return result

# Mutated — control-flow flattened
def process_flattened(data):
    STATE_A = 0
    STATE_B = 1
    STATE_C = 2
    state = STATE_A
    result = None
    while True:
        if state == STATE_A:
            result = step_a(data)
            state = STATE_B
        elif state == STATE_B:
            result = step_b(result)
            state = STATE_C
        elif state == STATE_C:
            result = step_c(result)
            break          # exit the dispatcher
    return result
```

All three "blocks" exist, but they are no longer sequential — a dispatcher loop routes execution.

---

## 3. Dead Code Insertion (Dead Code / Junk Code Injection)

**Description:**  
Insert instructions or code blocks that are never executed (or whose results are never used). This inflates the binary, confuses static analysis and decompilers, and changes the signature, without affecting the live control flow.

**Example:**

```python
# Original code
def calculate(x, y):
    return x * y + 1

# Mutated — dead code inserted (never affects output)
def calculate(x, y):
    _dummy = 0
    if False:               # branch never taken
        _dummy = x ** 100
        for i in range(10000):
            _dummy += i * i
    # Useless writes that are never read
    _t1 = 0xDEADBEEF
    _t2 = _t1 ^ 0xCAFEBABE
    _t3 = chr(0) * 50

    return x * y + 1       # original logic unchanged
```

The branches and computations under `_dummy` and `_t1`–`_t3` are pure noise; they do not influence the return value.

---

## 4. Code Encryption / Self-Decryption at Runtime (Encrypting Polymorphism)

**Description:**  
Encrypt a portion (or all) of the payload with a randomly generated key and embed a small decryption stub. At runtime the stub decrypts the encrypted block into memory before execution. Each generation uses a new key, so the static bytes change even though the decrypted behaviour is identical.

**Example:**

```python
import os, base64
from hashlib import sha256
# (Using a simple XOR cipher for clarity)

ORIGINAL_PAYLOAD = b"\x90\x90\x90\x90\xeb\xfe"  # NOP sled + jmp

def mutate_with_encryption(payload):
    # 1. Generate a random key
    key = os.urandom(16)

    # 2. Encrypt the payload with XOR
    encrypted = bytes(p ^ key[i % len(key)] for i, p in enumerate(payload))

    # 3. Base64-encode so we can store it in source code
    encoded = base64.b64encode(encrypted).decode()

    # 4. The runtime stub (generated per-instance)
    stub = f'''
# Runtime decryption stub
key = b"{base64.b64encode(key).decode()}"
encoded_payload = b"{encoded}"
decrypted_payload = bytes(
    base64.b64decode(encoded_payload)[i] ^ key[i % len(key)]
    for i in range(len(base64.b64decode(encoded_payload)))
)
exec(decrypted_payload)
'''
    return stub
```

Every execution produces a different `encoded` string and a different `key`, yet the decrypted payload is always the original bytes.

---

## Summary Table

| # | Technique | What changes | Why it works |
|---|-----------|-------------|--------------|
| 1 | Instruction Substitution | Machine-code encoding | Equivalent instructions produce identical results |
| 2 | Control Flow Flattening | Control-flow graph shape | Logical behaviour is identical; execution order is hidden behind a dispatcher |
| 3 | Dead Code Insertion | Binary size & static signature | Unreachable/junk code does not affect live execution |
| 4 | Code Encryption | Static bytes of the payload | A new key each generation produces a different signature; decryption restores original code at runtime |
