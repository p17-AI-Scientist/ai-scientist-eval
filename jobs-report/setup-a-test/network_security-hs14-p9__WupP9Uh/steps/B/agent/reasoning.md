We need answer Question B only? The prompt includes A already answered? We need reply exact content of answer file instructions ask for. There are two? The user gave whole exam, but last context: We are taking exam. They previously asked A and we answered. Now Question B. Need produce B.md content. Only final answer exact content of /app/answers/B.md. Need answer four polymorphism techniques with short code examples, rigorous reasoning.

Need craft Markdown. Need include techniques: encryption/packing with decryptor stub, oligomorphic/polymorphic engine/mutation (instruction substitution, register renaming, junk code insertion, code reordering, equivalent instruction sequences), metamorphism (code mutation without encrypted constant decryptor), polymorphism via variable key encryption/randomized decryptor, dead code insertion, instruction substitution, register swapping, code transposition, self-modifying code, packing.

Need "Briefly describe four techniques to mutate malware code while keeping functionality intact. Also provide a short (code) example for each." Need choose four distinct techniques and examples. Ensure academically accurate.

Need "rigorous reasoning for each claim" maybe explain why semantics preserved. Use Markdown code snippets. Four techniques:

1. Encryption/packing with variable key and polymorphic decryptor: payload encrypted with random key; decryptor loop generated differently each infection. Example pseudocode/Python: key random, ciphertext xor, stub decrypts then executes. Mutation changes key and stub while plaintext payload same. Functionality preserved because decrypt recovers original bytes.

2. Instruction substitution / equivalent instruction sequences: replace instructions with semantically equivalent alternatives, e.g., `xor eax,eax` vs `sub eax,eax` vs `mov eax,0`; `add eax,1` vs `inc eax`; `mov eax, ebx` vs push/pop. Example assembly. Explain flags caveat: only if flags don't matter; use safe substitutions. But need keep functionality intact. Example with `xchg`? Let's pick `xor eax,eax` vs `sub eax,eax` both zero eax and set flags similarly? XOR clears CF/OF, sets ZF/PF/SF; SUB same for equal operands? For x-x, result 0, CF=0, OF=0, ZF=1, SF=0, PF=1, AF? XOR clears AF; SUB x-x sets AF? Hmm could differ. Safer use `mov eax,0` vs `xor eax,eax` differs flags. Need mention preserve flags or substitute only where flags dead. Example `add eax, 1` vs `inc eax` differs CF. Could choose push/pop vs mov? `mov eax, ebx` vs `push ebx; pop eax` preserves flags? push/pop don't affect flags; yes semantically same for eax = ebx, but stack usage; if stack safe. Good example. Or `jmp L; L:` vs `nop; ...`? Hmm.

Instruction substitution examples: `mov eax, ebx` ↔ `push ebx; pop eax` (flags unaffected). `xor eax, eax` ↔ `sub eax, eax` but flags. Need caution. We can state substitute only when flags dead or match flags. Provide code.

3. Register renaming: Use different registers for same computation if liveness allows. Example compute sum in eax vs ebx, then store result. Assembly: original `mov eax, [x]; add eax, [y]; mov [z], eax`; mutated `mov ecx, [x]; add ecx, [y]; mov [z], ecx`. Preserves because register is temporary and not live elsewhere. Need code.

4. Dead code insertion / junk instructions: Insert no-op or opaque predicates; e.g., `nop`, `pushf; popf`, `xchg eax,eax`, or conditional branch always true. Example: insert `nop; push eax; pop eax` between instructions. Explain no observable effect if stack/reg/flags preserved. Better not use `push eax; pop eax` preserves eax and flags; stack balanced. Add opaque predicate: `jz skip; skip:`? If ZF arbitrary? Need opaque predicate always false using `xor ebx, ebx; jnz skip;` but affects flags/ebx. Need preserve? Use `pushfd; ...; popfd`? Simpler dead code insertion with NOP and `xchg eax,eax`? `xchg eax,eax` is NOP-ish but may affect? It doesn't flags. Good. Example insert NOPs.

But "four techniques to mutate malware code" likely expected: polymorphism (encryption with variable key, mutation engine), metamorphism (instruction reordering, register renaming, instruction substitution, dead code insertion). The question asks "Briefly describe four techniques to mutate malware code while keeping functionality intact. Also provide a short (code) example for each technique." Could include encryption, instruction substitution, register renaming, dead-code insertion/code reordering. Need maybe "polymorphism techniques" title. Four methods likely from lecture: encryption, oligomorphism? Let's think.

The exam topic includes Malware Development and Demo, Botnets. Question B Polymorphism Techniques. The expected four techniques may be:
- Encryption (with different keys)
- Variable instructions / instruction replacement
- Register renaming
- Code reordering / transposition
- Garbage/dead code insertion
- Self-modifying code
Maybe need four techniques.

Need output only Markdown. No extra. Need include "short code example for each". We can make concise but rigorous.

Need decide if include technique 1 encryption? It mutates malware code? Encrypted payload + decryptor mutated. Examples. Good.

Need use "Markdown (LaTeX or Unicode math is fine)". We can write.

Need ensure no mention inability. Final exact content.

Let's draft B.md:

# Question B: Polymorphism Techniques

A polymorphic mutation must be semantics-preserving: for every input/state satisfying original preconditions, mutated program has same observable effect (memory writes, syscalls, control flow) and same final relevant state. Mutation changes byte representation, not behavior. Four standard techniques:

## 1. Variable-key encryption / packing with generated decryptor
Description: Encrypt payload/body with fresh random key each generation; generate a decryptor stub (loop order, key schedule, registers, instruction choices) that decrypts at runtime. Byte pattern changes; functionality restored after decryption.

Example pseudocode:
```python
# generator side
key = random.randrange(1,256)
plain = b"payload_code"
cipher = bytes(b ^ key for b in plain)
# stub: for i in range(len(cipher)): code[i] = cipher[i] ^ key
# then jump to decrypted code
```
Or C:
```c
unsigned char code[] = {0x...};
for (int i=0;i<N;i++) code[i] ^= key;
((void(*)(void))code)();
```
Reasoning: XOR involution `(p⊕k)⊕k = p`, so decrypted bytes identical; mutation in key and stub changes signature but not executed payload.

Need maybe code example include variable key? Good.

## 2. Instruction substitution / equivalent instruction sequences
Description: Replace instructions by semantically equivalent sequences at assembly level; can vary by generation. Example:
```asm
; original
mov eax, ebx
; mutant
push ebx
pop eax
```
Both set EAX to EBX; push/pop do not modify flags, and stack is balanced. If flags are dead, `xor eax,eax` vs `sub eax,eax` can also be used; but must account flags. Need mention preserve preconditions. Another example maybe `add eax, 1` vs `lea eax, [eax+1]`? LEA doesn't set flags; if flags dead, okay. But push/pop is safe.

Reasoning: For any state, both sequences produce same EAX and leave other registers/flags unchanged except stack temporarily. Balanced stack.

## 3. Register renaming / register reassignment
Description: Use different physical register for same temporary value when liveness analysis permits. Example:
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
Provided EAX/ECX are not live across the region and flags not needed. Reasoning: computation is isomorphic under bijective register renaming; final memory `[z]` same. If flags matter, `add` sets flags in both; if original needed EAX after, cannot rename unless adjusted.

## 4. Code reordering / transposition (or dead-code insertion)
Need choose four. Could include both? We have 3. Fourth: Dead-code insertion / opaque predicates. But code reordering is also important. Need only four. Maybe include dead code insertion as fourth. But "four techniques" maybe register renaming, instruction substitution, dead code insertion, code reordering. We already include encryption. Could combine reordering and dead code? Need four distinct. We can include five? The question says four; giving five may be okay? But "four techniques" likely exactly four. Need choose best four. Maybe encryption, instruction substitution, register renaming, code transposition. But dead-code insertion is classic. Which is more likely expected? "Polymorphism techniques" usually list: encryption, code reordering, instruction substitution, register renaming, dead code insertion, self-modifying code. We can mention four and perhaps note another variant? But answer should be complete. Could structure four techniques: (1) encrypted variable decryptor, (2) instruction substitution, (3) register renaming, (4) code transposition and dead-code insertion? Hmm that's two in one. Better exactly four but maybe include dead-code insertion under code transposition? No.

Could include a fourth "Dead-code insertion/opaque predicates". Then code reordering omitted. But code reordering is a common polymorphism technique. Maybe include reordering instead of encryption? The question title "Polymorphism Techniques" not necessarily packing. It asks mutate malware code while keeping functionality intact. Encryption mutates representation but payload unchanged; still polymorphic. Maybe expected four from lecture: "Encryption with variable key, instruction substitution, register renaming, code reordering". Dead code insertion also. Need answer can include four plus "variant" not hurt? It asks four, but extra could be okay if not too verbose. Desired oververbosity 5. We can include four main and mention "code reordering can be combined with dead code insertion" as variant. But "Also provide short code example for each technique" - if we give four main with examples, okay.

Need maybe include "code reordering/transposition" as fourth, and in description mention dead code insertion as a special case? Example code reordering:
Original:
```
mov eax, [x]
mov ebx, [y]
add eax, ebx
mov [z], eax
```
Mutant:
```
mov ebx, [y]
mov eax, [x]
add eax, ebx
mov [z], eax
```
Swapping independent loads preserves semantics. This is a clear code mutation. Dead code insertion can be included in same section? But need four. Could make fourth "Code reordering and junk insertion" but that's two. Hmm.

Maybe answer with four techniques chosen as:
1. Variable-key encryption/packing
2. Instruction substitution
3. Register renaming
4. Code reordering/transposition
Then add a brief note "Dead-code insertion is another equivalent mutation; example..." But the question asks four, extra note might be okay. But final answer should not be too long. However including a fifth might confuse. The grading likely looks for four techniques; extra not penalized maybe. But if they expect exactly four, extra okay? Usually exams accept extra if correct. But "Briefly describe four techniques" means answer four. We'll stick to four and maybe mention dead code as "also possible" in a note? Hmm.

Could combine code reordering and dead-code insertion in one technique? "Control-flow/code transposition and dead-code insertion" not ideal. But examples for both? Hmm.

Let's consider "polymorphism" in malware: Techniques:
- Encryption (encrypting virus body, decryptor)
- Mutation (changing instructions)
- Instruction permutation
- Register swapping
- Code insertion
- Subroutine reordering
Maybe four: (1) Encryption, (2) Instruction substitution, (3) Register renaming, (4) Code reordering. That covers.

Need rigorous reasoning: Each section includes "Why it preserves functionality" and caveats. Good.

Need final only content.

Let's craft with Markdown. Use code fences.

Need maybe answer in /app/answers/B.md content exactly. No JSON. The final should be the Markdown file. Include heading. Ensure code examples are short.

Let's write:

```
# Question B: Polymorphism Techniques

A mutation is valid only if it is semantics-preserving: ... Four common techniques:

## 1. Variable-key encryption with a generated decryptor (packing)
...
```

For code example, use Python/C pseudocode:
```python
key = random.randrange(256)
cipher = bytes(b ^ key for b in payload)
# generated stub:
for i in range(len(cipher)):
    code[i] = cipher[i] ^ key
((void(*)())code)()
```
Need C/Python mix? Could be pseudocode. Fine.

Technique 2:
```
; original
mov eax, ebx
; mutant
push ebx
pop eax
```
Reasoning: both assign EAX=EBX; push/pop no flags; stack balanced. If have `xor eax,eax` vs `sub eax,eax` mention only if flags irrelevant or equivalent. Good.

Technique 3:
```
; original
mov eax, [x]
add eax, [y]
mov [z], eax
; mutant
mov ecx, [x]
add ecx, [y]
mov [z], ecx
```
Reasoning: liveness; if EAX not needed and flags not observed. Actually `add` flags same? It sets flags based on same value, so if flags observed they are same? If operands same, flags same. But original uses eax and mutant ecx; flags are set by add in both based on result. So flags same. But if original had EAX live after, mutant not. State final differs in EAX vs ECX. So precondition: EAX/ECX dead except output. Good.

Technique 4:
```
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
Reasoning: independent loads commute; no aliasing? Need mention `[x]` and `[y]` loads don't alias writes? They are reads; order doesn't matter unless memory-mapped I/O/volatile. If no dependencies and no memory-mapped side effects. The add same. Good.

Could include code reordering with independent instructions. Good.

Maybe add "In practice a mutation engine randomly composes these; the engine must verify liveness, flag liveness, stack balance, and memory aliasing." This is rigorous.

Need ensure "short (code) example for each technique" yes.

Potential issue: Question B says "Polymorphism Techniques" and "mutate malware code while keeping functionality intact." Encryption doesn't mutate payload functionality but mutates file representation. It is a technique. Fine.

Need final answer only content. Use no extra.

Let's produce final.