# Question B – Polymorphism Techniques

In a malware context *polymorphism* refers to the ability of a malicious program to change its binary representation on each infection or execution while preserving its original semantics.  The following four techniques are routinely used to achieve this goal.  For each technique we give a short description, a rationale for why it does **not** alter the functional behaviour, and a minimal illustrative code fragment.

---

## 1. Instruction Substitution / Register Re‑ordering

**Description** – The same logical operation can be expressed by several equivalent instruction sequences.  By randomly substituting one for another (e.g., using `xor` vs. `sub` with a constant, or swapping the order of independent registers) the resulting byte‑code differs but the effect on program state is unchanged.

**Why functionality is preserved** – The CPU’s execution model guarantees that two instruction sequences that are mathematically equivalent produce identical register and memory states when the surrounding context (flags, memory) is the same.  Therefore the malware’s logic remains intact.

**Example (x86‑64 AT&T syntax)** – Replace a simple register copy with an equivalent `xor`‑based move.

```asm
; original
    mov    %rax, %rbx          # copy RAX → RBX

; substituted version (still copies RAX to RBX)
    xor    %rbx, %rbx          # clear RBX
    sub    %rax, %rbx          # RBX = 0 - RAX
    neg    %rbx                # RBX = -(-RAX) = RAX
```

Both snippets leave `%rbx` containing the original value of `%rax`.

---

## 2. Encrypted / Packed Payload with Decryption Stub

**Description** – The core malicious payload is encrypted (or compressed) at rest.  At runtime a small *stub* decrypts the payload into memory and jumps to it.  By using a different symmetric key or a different encryption algorithm on each build, the on‑disk binary looks different while the decrypted code is identical.

**Why functionality is preserved** – The decryption routine computes the same plaintext from the ciphertext; once decrypted, execution proceeds on the original code, so the observable behaviour does not change.

**Example (C – XOR‑encrypted shellcode)**

```c
unsigned char key = 0x5A;                 // key changes per build
unsigned char enc[] = {0x1F,0x3C,0x7A};    // encrypted "payload"

void decrypt_and_exec(void) {
    for (size_t i = 0; i < sizeof(enc); ++i)
        enc[i] ^= key;                    // in‑place decryption
    ((void(*)())enc)();                  // jump to payload
}
```

Only the `key` and the ciphertext bytes differ; the decrypted payload—the same for every variant—remains functionally unchanged.

---

## 3. API‑Hashing / Dynamic Symbol Resolution

**Description** – Instead of linking to library functions by name (e.g., `LoadLibraryA`, `GetProcAddress`), the malware stores a hash of the function name and resolves it at runtime by enumerating the export table.  Changing the hash algorithm, the seed value, or the order of enumeration results in a different binary, yet the resolved address points to the same API function.

**Why functionality is preserved** – The runtime resolution always yields the same function pointer; the hash is only a different representation of the identifier.

**Example (C – simple djb2 hash for `MessageBoxA`)**

```c
DWORD api_hash(const char *s) {
    DWORD h = 5381;
    while (*s) h = ((h << 5) + h) + (BYTE)*s++; // djb2
    return h;
}

// hash of "MessageBoxA" computed at compile‑time (may differ per build)
DWORD msgbox_hash = 0x3C2FA6A4U; // value depends on seed/algorithm

typedef int (__stdcall *MsgBox)(HWND, LPCSTR, LPCSTR, UINT);

MsgBox resolve_msgbox(void) {
    HMODULE lib = LoadLibraryA("user32.dll");
    // iterate Export Table and compare hash values …
    // when match found, return function pointer
    // (implementation omitted for brevity)
    return (MsgBox)found_addr;
}
```

Only the constant `msgbox_hash` (or the hash function itself) changes across variants, while the eventual call `resolve_msgbox()->MessageBoxA(...)` stays the same.

---

## 4. Junk / Dead‑Code Insertion (Opaque Predicates)

**Description** – Random blocks of code that have no effect on program state (e.g., calculations whose result is never used, or branches guarded by predicates that are always true/false) are interleaved with the real logic.  The compiler or assembler will keep these bytes, so the binary differs.

**Why functionality is preserved** – The inserted statements do not modify any observable state that the rest of the program depends on; they are *dead* from the point of view of program semantics.

**Example (C – opaque predicate)**

```c
int legitimate(int x) {
    return x * 2;
}

int polymorphic(int x) {
    // --- opaque predicate block (always true) ---
    if ((x ^ x) == 0) {                     // always true
        int dummy = (x * 12345) / 12345;    // dummy computation
        (void)dummy;                       // suppress unused‑var warning
    }
    // real functionality unchanged
    return legitimate(x);
}
```

The `if` block adds several bytes to the compiled binary but does not affect the return value; each build can generate a different opaque predicate or dummy computation, yielding a distinct binary.

---

## Summary

1. **Instruction substitution / register re‑ordering** – swaps equivalent instructions.
2. **Encrypted/packed payload with a decryption stub** – changes ciphertext/key per build.
3. **API‑hashing and dynamic resolution** – replaces explicit symbol names with computed hashes.
4. **Junk/dead‑code insertion with opaque predicates** – injects harmless statements.

All four techniques keep the logical behaviour of the malware unchanged while producing a visibly different executable, thereby impeding signature‑based detection.
