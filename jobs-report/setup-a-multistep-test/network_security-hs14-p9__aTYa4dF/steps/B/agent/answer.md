**/app/answers/B.md**

# Polymorphism Techniques for Malware Mutation  

In the context of malware, *polymorphism* denotes the ability of a malicious program to generate many syntactically different but semantically equivalent variants of itself.  
The goal is to defeat signature‑based detection while preserving the original functionality.  
Below are four common techniques together with a short illustrative code fragment for each one. All examples are deliberately minimal and written in C/inline‑assembly; they are **not** functional payloads but they show the transformation that a polymorphic engine could apply.

---

## 1. Instruction/Sub‑opcode Substitution  

**Idea.**  
Many processor instructions have several encodings that produce the same effect (e.g., `xor eax, eax` vs. `sub eax, eax`). By randomly picking an equivalent encoding, the binary’s byte pattern changes while the executed semantics stay unchanged.

**Why it works.**  
Signature scanners usually match exact byte sequences. Re‑encoding the same logical operation yields a different byte fingerprint, breaking a naïve static hash or pattern match.

**Example (x86‑64).**  

| Original instruction | Equivalent alternatives |
|----------------------|--------------------------|
| `xor rax, rax`       | `sub rax, rax`  <br> `xor eax, eax` (zero‑extends) <br> `mov rax, 0` |

```c
/* Original payload */
void payload(void) {
    __asm__ volatile ("xor %%rax, %%rax\n\t"
                      "inc %%rax\n\t"          // rax = 1
                      : : : "rax");
}

/* Polymorphic variant – instruction substitution */
void payload(void) {
    __asm__ volatile ("sub %%rax, %%rax\n\t"   // same as xor rax,rax
                      "inc %%rax\n\t"
                      : : : "rax");
}
```

Both binaries set **RAX = 1**, but the first uses the canonical `xor` while the second uses `sub`. An IDS that only knows the byte pattern for `xor rax, rax` will miss the second variant.

---

## 2. Register Renaming & Operand Swapping  

**Idea.**  
When a register is not *live* across an operation, any other register of the same class can be substituted. The compiler may also swap source/destination operands when the instruction is commutative (e.g., `add eax, ebx` ↔ `add ebx, eax`).

**Why it works.**  
Changing the register allocation changes the register‑relative byte codes and the data‑flow graph, thwarting signatures that bind to particular register usage.

**Example (C with inline‑asm).**  

```c
/* Variant A – uses EAX and EBX */
void add_ab(void) {
    __asm__ volatile ("mov $5, %%eax\n\t"
                      "mov $7, %%ebx\n\t"
                      "add %%ebx, %%eax\n\t"   // eax = eax + ebx
                      "nop\n\t"
                      : : : "eax","ebx");
}

/* Variant B – registers renamed (ECX, EDX) and operands swapped */
void add_ab(void) {
    __asm__ volatile ("mov $5, %%ecx\n\t"
                      "mov $7, %%edx\n\t"
                      "add %%ecx, %%edx\n\t"   // edx = edx + ecx (same result)
                      "nop\n\t"
                      : : : "ecx","edx");
}
```

Both functions compute `5+7` and leave the result in a register, yet the register names and operand order differ, producing distinct machine code.

---

## 3. Control‑Flow Flattening with Opaque Predicates  

**Idea.**  
The original linear control flow (e.g., `if … else …`) is replaced by a *dispatcher* loop that jumps to *basic blocks* based on a state variable. The decision values are produced by *opaque predicates* – expressions whose outcome is known to the author at compile time but difficult for static analysis to prove.

**Why it works.**  
Flattened code destroys the recognizable patterns of common control‑flow constructs, and the added opaque predicates inflate the CFG with dead or always‑true/false branches, confusing heuristic and pattern‑based detectors.

**Example (C).**  

```c
/* Original simple logic */
int foo(int x) {
    if (x > 10)
        return x - 1;
    else
        return x + 1;
}

/* Flattened + opaque predicate version */
int foo(int x) {
    int state = 0;          // dispatcher state
    int result = 0;
    while (1) {
        switch (state) {
        case 0:                     // entry
            /* opaque predicate: ((x*0)==0) is always true */
            if ((x * 0) == 0) {
                state = (x > 10) ? 1 : 2;
                continue;
            }
        case 1:                     // branch x>10
            result = x - 1;
            state = 3;
            continue;
        case 2:                     // branch x<=10
            result = x + 1;
            state = 3;
            continue;
        case 3:                     // exit
            return result;
        }
    }
}
```

The function still returns `x‑1` for `x>10` and `x+1` otherwise, but the control flow is now a single dispatcher loop with an opaque check (`x*0 == 0`). Static scanners that look for the classic `if/else` pattern will not find it.

---

## 4. Encrypted/Obfuscated Code Stubs (Decrypt‑and‑Execute)  

**Idea.**  
The malicious payload is stored encrypted (or otherwise obfuscated) in the binary. At runtime a small *stub* decrypts it into a writable/execute‑only memory region and jumps to it. The stub itself may be generated on‑the‑fly (different keys, register usage, or loop constructs), producing many distinct binaries.

**Why it works.**  
Signature engines cannot see the real instructions because they are hidden behind encryption. Only the stub is visible, and if the stub is polymorphic the same technique defeats both static and many dynamic heuristics that rely on known decryption patterns.

**Example (C, XOR‑encrypted stub).**  

```c
/* Encrypted payload (xor‑encoded) */
unsigned char enc_payload[] = {
    0x4A, 0x0F, 0x5E, 0x5A   // <-- encrypted bytes (original: 0x01 0x02 0x03 0x04)
};

/* Decrypt‑and‑execute stub */
void run_payload(void) {
    const unsigned char key = 0x4B;       // simple static key
    size_t len = sizeof(enc_payload);
    unsigned char *buf = (unsigned char *)malloc(len);

    /* 1️⃣  Polymorphic variation: unrolled loop vs. memcpy‑like loop */
    for (size_t i = 0; i < len; ++i) {    // variant may be unrolled or use SIMD
        buf[i] = enc_payload[i] ^ key;    // XOR decryption
    }

    /* 2️⃣  Polymorphic variation: mark memory executable */
    #ifdef _WIN32
        DWORD old;                         // Windows – VirtualProtect
        VirtualProtect(buf, len, PAGE_EXECUTE_READ, &old);
    #else
        mprotect(buf, len, PROT_READ | PROT_EXEC);
    #endif

    /* 3️⃣  Transfer control */
    ((void (*)(void))buf)();               // jump to decrypted code
}
```

A polymorphic engine could:
* change the decryption key each build,
* replace the `for` loop with an inline assembly sequence,
* insert junk arithmetic on the key,
* use a different memory‑protection API, etc.  
Consequently every compiled malware sample bears a unique stub while the hidden payload stays constant.

---

### Summary  

| Technique | Core Mechanism | Typical Polymorphic Variations |
|-----------|----------------|--------------------------------|
| **Instruction substitution** | Use alternate op‑codes that produce identical results. | Randomly pick among `xor`, `sub`, `mov 0`, etc.; vary prefixes. |
| **Register renaming & operand swapping** | Re‑assign registers and exploit commutativity. | Different register allocation, change source/destination ordering, insert dummy moves. |
| **Control‑flow flattening + opaque predicates** | Replace structured flow with dispatcher and always‑true/false predicates. | Vary the dispatcher variable, embed different opaque expressions, reorder blocks. |
| **Encrypted stub (decrypt‑and‑execute)** | Hide real payload behind encryption; stub decrypts at runtime. | Change encryption algorithm/key, mutate stub loops, randomize memory‑protection calls, add junk code. |

These transformations collectively increase the entropy of the binary’s static representation, making signature‑based detection far less reliable while preserving the original malicious semantics.
