# Question B: Polymorphism Techniques

A polymorphic engine applies a semantics-preserving transformation \(T\) to a program \(P\), producing a variant \(T(P)\) with the same observable behavior as \(P\). Correctness requires respecting register/flag liveness, memory aliasing, control-flow dependencies, and OS memory permissions. Four common techniques are:

## 1. Encryption/packing with a mutated decryptor stub

The payload is stored encrypted, and each variant uses a different key and a syntactically mutated decryptor. Functionality is preserved because the original payload is reconstructed before execution.

```c
/* Conceptual variant generator */
def make_variant(payload, key):
    enc = bytes(b ^ key for b in payload)
    return f"""
    unsigned char buf[] = {list(enc)};
    for (unsigned i = 0; i < sizeof(buf); i++)
        buf[i] ^= {key};          /* key and loop form vary */
    invoke(buf, sizeof(buf));     /* decrypted payload is identical */
    """
```

Correctness condition: the key and ciphertext must match, decryption must occur before use, and the memory must be executable or mapped appropriately.

## 2. Equivalent instruction substitution

One instruction or short sequence is replaced by a different sequence with the same effect.

```asm
; original
mov eax, 5
add eax, 7

; variant
mov eax, 5
lea eax, [eax+7]    ; same result; LEA does not modify flags
```

Correctness condition: if the original instruction’s flags are live afterward, the substitution must also preserve those flags, e.g. by saving/restoring them or by choosing a substitution with identical flag behavior.

## 3. Dead-code insertion / junk instructions

Instructions with no net effect are inserted to change the byte pattern.

```asm
; original
mov eax, [esi]
add eax, ebx
mov [edi], eax

; variant
mov eax, [esi]
push ecx
pop ecx             ; no net change, no flag change
lea edx, [edx+0]    ; rewrites same value, no flag change
add eax, ebx
mov [edi], eax
```

Correctness condition: the inserted code must not clobber live registers, change live flags, or touch memory that affects later behavior. If it does, the affected state must be saved and restored.

## 4. Register/variable renaming

The computation is rewritten using different registers or variables.

```asm
; original
mov eax, [esi]
add eax, ebx
mov [edi], eax

; variant
mov ecx, [esi]
add ecx, ebx
mov [edi], ecx
```

At a higher level:

```c
// original
t = a + b;
out = t * c;

// variant
u = a + b;
out = u * c;
```

Correctness condition: the renaming must be injective over live values, the replacement register/variable must not already hold a live value, and instructions that implicitly use specific registers must be handled explicitly.
