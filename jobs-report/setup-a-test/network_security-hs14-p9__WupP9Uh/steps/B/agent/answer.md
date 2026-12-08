# Question B: Polymorphism Techniques

A mutation is valid only if it is **semantics-preserving**: for every reachable program state and input, the mutated code must have the same observable behavior as the original—same memory writes, same system calls, same control flow, and same final live register/memory values. The byte representation may change, but the program’s behavior must not.

Four standard techniques are:

## 1. Variable-key encryption/packing with a generated decryptor

The malware body is encrypted with a fresh random key for each generation. A generated decryptor stub decrypts the body at runtime and then transfers control to it. The encrypted bytes and the decryptor’s instruction sequence change, but the decrypted payload is identical.

```python
key = random.randrange(1, 256)
cipher = bytes(b ^ key for b in payload)

# Generated decryptor stub (pseudocode):
for i in range(len(cipher)):
    code[i] = cipher[i] ^ key
execute(code)
```

**Why it preserves functionality:** XOR is an involution:  
\((p \oplus k) \oplus k = p\).  
Thus decryption recovers exactly the original payload bytes. The mutation changes the key and decryptor shape, not the executed plaintext semantics.

## 2. Instruction substitution / equivalent instruction sequences

An instruction is replaced by a different instruction sequence with the same effect. For example:

```asm
; original
mov eax, ebx

; mutant
push ebx
pop eax
```

**Why it preserves functionality:** Both sequences assign `EAX = EBX`. `push`/`pop` do not modify flags, and the stack is balanced. Other substitutions, such as `xor eax, eax` vs. `sub eax, eax`, are valid only when the differing flag effects are dead or matched.

## 3. Register renaming / register reassignment

A temporary computation is moved to a different register when liveness analysis shows the original register is not needed afterward.

```asm
; original
mov eax, [x]
add eax, [y]
mov [z], eax

; mutant
mov ecx, [x]
add ecx, [y]
mov [z], ecx
```

**Why it preserves functionality:** Provided `EAX`/`ECX` are not live outside this region, the computation is isomorphic under a register renaming. The same value is computed and stored to `[z]`; the `add` also produces the same flags because the operands are the same.

## 4. Code reordering / instruction transposition

Independent instructions are reordered so long as their dependencies and side effects are preserved.

```asm
; original
mov eax, [x]
mov ebx, [y]
add eax, ebx
mov [z], eax

; mutant
mov ebx, [y]
mov eax, [x]
add eax, ebx
mov [z], eax
```

**Why it preserves functionality:** The two loads read independent locations and do not affect each other; the `add` still uses the same values. The reordering is valid because there is no data dependency or aliasing/side-effect conflict between the swapped instructions.

In practice, a polymorphic engine randomly composes such transformations, but it must verify register/flag liveness, stack balance, and memory-aliasing constraints to ensure the mutation remains semantics-preserving.
