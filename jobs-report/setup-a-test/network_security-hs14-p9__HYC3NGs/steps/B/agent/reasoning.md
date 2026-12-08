We need answer B only? User says "Write your complete answer to /app/answers/B.md". We need provide exact content of answer file. Need craft Markdown describing four polymorphism/mutation techniques with code examples. Need rigorous reasoning. Could include encryption, variable/register renaming/instruction substitution, code reordering/insertion of junk, self-modifying/ metamorphic, packing, API obfuscation. Need four techniques mutate malware code while functionality intact, short code example each.

Need produce Markdown. Since only file graded, answer should be complete. Need maybe mention these are conceptual examples, not executable malware? But exam asks malware development. We can provide benign code snippets illustrating transformations. Need avoid harmful? This is educational exam. We can discuss polymorphism. Could use pseudocode/C and Python examples.

Need ensure "four techniques". We can choose:
1. Instruction substitution (equivalent instruction sequences) / instruction obfuscation.
2. Register/variable renaming and dead code insertion (or code transposition) maybe separate.
3. Encryption/packing with runtime decryptor (polymorphic engine mutates decryptor) - but encryption itself is not polymorphism unless decryptor mutates. Explain.
4. Self-modifying code / metamorphic code using code permutation and junk insertion. Need four distinct.

Maybe better:
- Dead-code insertion (junk instructions).
- Instruction substitution / equivalent instruction sequences.
- Register renaming / variable renaming.
- Code transposition / block reordering.
- Packing/encryption with mutated decryptor stub.
Need four. Provide code examples for each. Could include assembly snippets.

Need rigorous reasoning: define polymorphism, mutation preserves semantics. For each: transformation, why functionality intact, example. Need short code examples. Need maybe mention limitations: dead code must preserve flags/stack/memory; substitution must preserve flags; reordering must respect dependencies; encryption requires correct key/decryptor and memory permissions.

Let's craft in Markdown. Need not overdo. The answer file content only. Use headings. Include JSON? No, B.md Markdown.

Need include maybe "Technique 1: Equivalent instruction substitution". Example x86 assembly:
Before:
```
xor eax, eax
inc eax
```
After:
```
mov eax, 1
```
But semantics same? xor+inc sets flags differently. If flags not used, safe. Better:
Before `add eax, 1`; after `lea eax, [eax+1]` (LEA doesn't affect flags, so only if flags not needed; or `inc` changes flags except CF). Need choose semantically equivalent including flags? Hard. Could use `mov ebx, eax; add ebx, 1`? Hmm.

Simpler high-level C: replace `x = x + 1;` with `x += 1;` not malware. Need show code mutation. For assembly, use `push`/`pop`? Hmm.

Instruction substitution example preserving result only:
```
; original
mov eax, 5
add eax, 7
; mutated
mov eax, 12
```
This preserves final eax but not flags. If flags dead, okay. Or `mov eax,5; lea eax,[eax+7]` preserves result, no flags. The original `add` sets flags; if flags not used, safe. Mention requirement.

Dead code insertion example:
```
; original
mov eax, [esi]
add eax, ebx
; mutated
mov eax, [esi]
push ecx
pop ecx          ; junk, net no change
xor edx, edx
add edx, 12345   ; dead, edx unused
add eax, ebx
```
Need ensure push/pop preserves ecx, xor/add edx changes flags? That's a problem: dead code inserted before `add` can alter flags, but if flags not live, okay. But `push ecx; pop ecx` doesn't affect flags. `xor edx,edx; add edx,123` affects flags. If flags not used. Could use `nop` or `pushfd/popfd`? Maybe dead code that doesn't affect flags: `push ecx; pop ecx` no flags; `xchg`? no. Use `lea edx, [edx+0]` no flags. But `lea` with same? `lea edx,[edx+0]` no flags. Example:
```
push ecx
pop ecx
lea edx, [edx+0]
```
No flags, no net effect if edx not used? `lea edx,[edx+0]` writes edx same value. Good.

Register renaming: original:
```
mov eax, [esi]
add eax, ebx
mov [edi], eax
```
mutated:
```
mov ecx, [esi]
add ecx, ebx
mov [edi], ecx
```
Need ensure ecx free. Semantics same if eax/ecx not aliased and eax not live after. Could mention mapping.

Code transposition / block reordering: Original:
```
A: mov eax, [esi]
B: add eax, ebx
C: mov [edi], eax
```
Mutated with independent block moved:
```
jmp skip
junk:
  push ecx; pop ecx
skip:
mov eax,[esi]
add eax,ebx
mov [edi],eax
```
But that's junk insertion not reordering. For reordering independent blocks:
Original:
```
x = a+b;
y = c+d;
```
Mutated:
```
y = c+d;
x = a+b;
```
If independent. Code example C:
```
// original
t1 = a + b;
t2 = c + d;
// mutated
t2 = c + d;
t1 = a + b;
```
Need malware context maybe assembly:
```
; original
mov eax, [a]
add eax, [b]
mov ecx, [c]
add ecx, [d]
; mutated
mov ecx, [c]
add ecx, [d]
mov eax, [a]
add eax, [b]
```
Need mention dependencies.

Encryption/packing with mutated decryptor: Example Python-like:
```
payload = b"\x90..."  # encrypted
key = 0x5A
stub = bytes([b ^ key for b in payload])
# runtime: decrypt then execute
```
But to be polymorphic, mutate decryptor: e.g., use different instruction sequences/keys each generation. Provide short code:
```
def make_stub(enc, key):
    return f"""
    unsigned char buf[] = {enc};
    for (int i=0; i<sizeof(buf); i++) buf[i] ^= {key};
    ((void(*)())buf)();
    """
```
Mutation: choose key and register/variable names. Need mention memory permissions and correct key.

Could also include "metamorphic engine" but four techniques enough. Need "polymorphism techniques" maybe include "encryption with variable key", "instruction substitution", "dead code insertion", "register renaming", "code transposition". Need four. We can give five? The question asks four; giving four is fine. Could include a note about "polymorphism vs metamorphism" maybe. Need rigorous reasoning.

Need answer in Markdown. Should include introductory definition: polymorphism mutates syntactic form while preserving observable behavior; the mutation engine ensures semantic equivalence. The examples are benign sketches; actual malware would need to handle flags, dependencies, memory protection, etc.

Need be careful with "code example for each technique". We'll include code blocks.

Potential issue: The exam expects "malware development and demo" but we can provide conceptual code. Need not include actual harmful payload. Good.

Need produce final only Markdown content. No code execution.

Let's craft robust answer:

# Question B: Polymorphism Techniques

Definition: A polymorphic engine produces new byte-level variants of same program. Correctness: transformation T must satisfy for all inputs/state, behavior(P) = behavior(T(P)) modulo unobservable details (timing, register/flag liveness, memory layout). Four techniques:

1. Dead-code insertion / junk code. Insert instructions that have no net effect or whose effects are on dead registers/flags. Example assembly:
```
; original
mov eax, [esi]
add eax, ebx
mov [edi], eax

; mutated
mov eax, [esi]
push ecx
pop ecx        ; net no change, no flags
lea edx, [edx+0] ; rewrites same value, no flags
add eax, ebx
mov [edi], eax
```
Need note `ecx`/`edx` must be dead or saved/restored; `lea` no flags. If flags live, use `pushfd/popfd` or avoid flag-affecting junk.

Actually `push ecx; pop ecx` preserves ecx, no flags. `lea edx,[edx+0]` preserves edx, no flags. But if edx is used later? It writes same value so fine. Good.

2. Instruction substitution / equivalent instruction sequences. Replace one instruction with another or sequence with same effect. Example:
```
; original
mov eax, 5
add eax, 7

; mutated
mov eax, 5
lea eax, [eax+7]   ; same result; LEA does not modify flags
```
Need if original ADD flags are used, add a `pushfd/popfd`? Actually `lea` doesn't set flags; if flags are live after, not equivalent. Could use `pushfd; add eax,7; popfd`? That preserves flags but changes stack temporarily. Or say when flags are dead. Better example: substitute `add eax, 1` with `inc eax`? Flags differ in CF. Hmm.

Maybe use `xor eax,eax` vs `sub eax,eax`? Both set flags similarly? `xor eax,eax` sets ZF=1, CF=0, OF=0; `sub eax,eax` sets ZF=1, CF=0, OF=0, SF=0, PF=1? Actually xor sets PF based on result (0 -> PF=1), sub also result 0 -> PF=1; AF? xor clears AF? Sub sets AF? For eax-eax, AF=0? likely. But not guarantee. Simpler high-level: `x = x + 1` -> `x = 1 + x` not interesting. Could use arithmetic identity: `x = x * 1` -> `x = x + 0`. But code example.

We can use C:
```
// original
int f(int x) { return x + 1; }
// mutated
int f(int x) { return x - (-1); }
```
This is equivalent for signed int? overflow? In C signed overflow UB; use unsigned. `return x + 1` vs `return x - (~0u)`? Hmm. For unsigned, `x + 1` vs `x - 0xFFFFFFFF` same modulo 2^32. Good. But assembly is better.

Maybe use `lea` and note flags dead. Fine.

3. Register/variable renaming. Example:
```
; original
mov eax, [esi]
add eax, ebx
mov [edi], eax

; mutated (eax -> ecx)
mov ecx, [esi]
add ecx, ebx
mov [edi], ecx
```
Need note `ecx` is not live and no alias. Semantics preserved because computation is isomorphic under renaming. Could include variable renaming in high-level:
```
a = b + c; d = a * e;
// mutated
t = b + c; d = t * e;
```
But assembly enough.

4. Code transposition / block reordering (or instruction reordering). Example:
```
; original
mov eax, [a]
add eax, [b]
mov ecx, [c]
add ecx, [d]

; mutated
mov ecx, [c]
add ecx, [d]
mov eax, [a]
add eax, [b]
```
Correct if blocks are independent (no shared registers/flags/memory aliases). Need mention preserve dependencies and control flow. Could also use jump to reorder blocks:
```
jmp L2
L1: ...
L2: ...
```
But example above is fine.

Maybe include encryption/packing as fifth? The question asks four; could include as "additional common technique" but not necessary. Actually "Polymorphism techniques" often include encryption, oligomorphism, metamorphism. But four techniques to mutate malware code while keeping functionality. We can include encryption with mutated decryptor as one of four. Which four best? Dead-code insertion, instruction substitution, register renaming, code transposition. These are classic metamorphic transformations. Encryption is polymorphism via packing. The question says "Polymorphism Techniques" maybe expects "encryption, instruction permutation, register renaming, junk code insertion". Hmm.

Need answer four. The chosen four are acceptable. But maybe need mention "packing/encryption" because polymorphic malware often encrypts payload. However "mutate malware code while keeping functionality intact" could include encryption. But encryption changes the payload code and needs decryptor; functionality intact after decryption. I could add a fifth "Encryption/packing with polymorphic decryptor" as a bonus. But question says four; adding extra may not hurt. But "four techniques" maybe limit. Desired oververbosity 5. Need answer with four plus maybe a short note. If include five, still covers. But only four needed. To be safe, include exactly four distinct techniques, each with code. Maybe include encryption as part of one? No.

Could combine dead-code insertion and code transposition? Hmm.

Maybe use:
1. Encryption / packing with a mutated decryptor.
2. Instruction substitution.
3. Dead-code insertion.
4. Register renaming and code reordering combined? But "four techniques" need distinct.

I think classic answer: polymorphic techniques include:
- Encryption with variable key
- Instruction substitution
- Register renaming
- Dead code insertion / code permutation
Need code examples. I can make four: encryption, instruction substitution, dead code, register renaming. Code transposition as note? But code transposition is also good. The exam likely expects any four. I'll choose encryption, instruction substitution, dead-code insertion, code transposition/register renaming? Hmm.

Need "mutate malware code while keeping functionality intact" — encryption doesn't mutate original code? It encrypts payload; each infection has different encrypted bytes but the decrypted payload is identical. The decryptor stub mutates. It's a polymorphism technique. But "code" includes stub+encrypted payload. Fine.

Maybe final answer include "Four techniques (with one common extra noted)"? Could be okay. But exact four with code examples. Let's include encryption as technique 1, instruction substitution 2, dead-code insertion 3, register renaming and block reordering as technique 4? That's two in one, not ideal.

Let's include four: 
1. Encryption/packing with polymorphic decryptor stub.
2. Equivalent instruction substitution.
3. Dead-code/junk insertion.
4. Code transposition (block reordering) and register renaming? Hmm.

Better: Four explicit:
1. Encryption with variable key and mutated decryptor.
2. Equivalent instruction substitution.
3. Dead-code insertion.
4. Register renaming (and variable renaming).

Code transposition omitted. That's fine. But code transposition is a common mutation. The question doesn't require exhaustive. Register renaming is a mutation. Good.

Need code examples. For encryption example, use C/Python pseudo. Need be careful with code that executes buffer—could be considered malicious. But it's exam context. We can show decryption and "execute in a real engine"; the code snippet is benign. Maybe avoid actual execution. Use pseudocode:
```
def emit_stub(cipher, key):
    return f'''
      unsigned char b[] = {cipher};
      for (unsigned i=0;i<sizeof(b);i++) b[i] ^= {key};
      run_stub(b);
    '''
```
This is conceptual.

Need rigorous reasoning for each. Include "semantic preservation obligations" and "why not always safe". Good.

Let's draft:

```
# Question B: Polymorphism Techniques

A polymorphic engine applies a semantics-preserving transformation T to a program P: T(P) must have the same observable behavior as P. In practice the engine must respect register/flag liveness, memory aliasing, control-flow dependencies, and OS memory permissions. Four common techniques:

## 1. Encryption/packing with a mutated decryptor
...
```

Need code example:
```
# generation side (conceptual)
def make_variant(payload, key):
    enc = bytes(b ^ key for b in payload)
    return f"""
    unsigned char buf[] = {list(enc)};
    for (unsigned i = 0; i < sizeof(buf); i++)
        buf[i] ^= {key};          // key and loop form vary per variant
    invoke(buf, sizeof(buf));
    """
```
Need mention each variant uses different key, decryptor instruction order, register names, junk in stub. Payload after decryption identical, so functionality intact. Correctness requires key and ciphertext match, decryption before use, executable memory or loader.

## 2. Equivalent instruction substitution
Code:
```
; original
mov eax, 5
add eax, 7

; variant
mov eax, 5
lea eax, [eax+7]      ; result same; LEA does not alter flags
```
If flags live, preserve them (`pushfd`/`popfd`) or choose substitution that sets same flags. Need mention.

## 3. Dead-code insertion
Code:
```
; original
mov eax, [esi]
add eax, ebx
mov [edi], eax

; variant
mov eax, [esi]
push ecx
pop ecx               ; no net change, no flags
lea edx, [edx+0]      ; rewrites same value, no flags
add eax, ebx
mov [edi], eax
```
Correctness requires ecx/edx not needed for live state or restored; junk must not affect flags/memory used later. Could insert `nop` variants too.

## 4. Register/variable renaming
Code:
```
; original
mov eax, [esi]
add eax, ebx
mov [edi], eax

; variant
mov ecx, [esi]
add ecx, ebx
mov [edi], ecx
```
Preserves because computation is same under bijective renaming; requires ecx not live and no instruction expects eax specifically. Memory operands unchanged unless aliases handled. High-level:
```
// original
t = a + b; out = t * c;
// variant
u = a + b; out = u * c;
```
Need maybe "renaming registers and variables" as one technique.

Need mention "these transformations can be combined; a real polymorphic engine chooses random variants and corrects dependencies." Good.

Potential issue with `lea edx,[edx+0]`: In x86, `lea edx, [edx+0]` is valid and writes same. Good.

Need maybe include "instruction substitution example preserving flags" better? Could write:
```
; original
xor eax, eax
; variant
sub eax, eax
```
But flags? Both result zero, flags mostly same? Let's avoid.

Need include "code transposition" maybe as an extra short paragraph? The question says four. If I include a fifth, not harmful? But the grading may expect four. Extra could be fine. But "four techniques" maybe they want exactly. We can mention "A related fifth technique is code transposition..." No, better not.

Need answer file only. Use Markdown. No JSON. Provide final.

Double-check no need to write to file since cannot. The instruction says "Reply only with exact content of answer file". So final is Markdown.

Need maybe include "True/False" for A? User only asked B. But earlier they asked A too. The current request only describes B and submit to B.md. We should answer B only. The system says "You answer exam questions... Reply only with exact content of answer file that instructions ask for". So final should be B.md content. No A.json. Good.

Need maybe not mention "I cannot execute". Just answer.

Let's ensure code examples are "short". Good.

Need rigorous reasoning: For each technique, state correctness condition. Good.

Let's write final with moderate detail.

Potential improvement: Use "observable behavior" includes output, network traffic, file modifications. Good.

Let's final.