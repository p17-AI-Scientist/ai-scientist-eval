The user wants me to answer Question B from a university "Network Security" exam.
Topic: Polymorphism Techniques (4 points)
Task: Briefly describe four techniques to mutate malware code while keeping its functionality intact. Also provide a short (code) example for each technique.
Output format: Markdown file at `/app/answers/B.md`.

Wait, the prompt says "Write your complete answer to `/app/answers/B.md` in Markdown... Only this file is graded."
And the system prompt says: "Your reply is saved verbatim as that file."
So I need to output the markdown content for B.md directly.

Let's list four polymorphism techniques:
1. Instruction Substitution (Register swapping, equivalent instructions)
2. Code Obfuscation / Junk Code Insertion
3. Control Flow Flattening / Branch swapping
4. Encryption / Code packing (though this is sometimes considered a packer, polymorphic engines often use encryption with a decryption stub)
Wait, polymorphic specifically refers to mutating the code so antivirus signatures don't match, but functionality remains.
Common techniques:
- Register swapping: replacing instructions using one register with the same instruction using another register of the same size.
- Instruction substitution: replacing an instruction with a functionally equivalent but byte-different instruction (e.g., `add eax, 1` vs `inc eax`).
- Junk code insertion: adding dead code or irrelevant instructions that do not affect the execution flow.
- Control flow modification: using jumps that always evaluate to true, or swapping the order of independent basic blocks.
- Constant permutation / variable renaming (for source-level polymorphism, but the prompt says "mutate malware code", implying binary/assembler level). Let's stick to assembler/binary level or source-level equivalent.

Let's pick 4 clear ones:
1. Register Swapping
2. Instruction Substitution
3. Junk Code Insertion
4. Control Flow Manipulation (Jump manipulation / Basic block reordering)

Let's draft each with a brief description and a short code example.

1. **Register Swapping**
   Description: Replaces a register used in an instruction with another register of the same size. The operation's result remains identical, but the machine code bytes change, altering the signature.
   Example:
   ```assembly
   ; Original
   mov eax, ebx
   ; Mutated (swapping eax and ecx)
   mov ecx, ebx
   ; ... later ensure eax and ecx are swapped back or used consistently
   ```
   Actually, a better example is swapping registers in an arithmetic operation:
   `add eax, edx` -> `add ecx, edx` (assuming eax and ecx are interchangeable in context).
   Let's use a simple XOR self-clear example:
   Original: `xor eax, eax`
   Mutated: `xor ebx, ebx`

2. **Instruction Substitution**
   Description: Replaces an instruction with another instruction that performs the same logical operation but has a different opcode and encoding.
   Example:
   ```assembly
   ; Original: Increment eax by 1
   add eax, 1
   ; Mutated: Use the INC instruction
   inc eax
   ```
   Or:
   ```assembly
   ; Original: xor eax, 0 (clear eax)
   ; Mutated: mov eax, 0
   ```

3. **Junk Code Insertion**
   Description: Inserts meaningless instructions into the code stream that do not affect the program's state or execution flow. AV scanners scanning for sequential byte patterns will fail to match the mutated signature.
   Example:
   ```assembly
   ; Original
   push eax
   add ebx, 5
   pop eax
   ; Mutated (with junk)
   push eax
   xor eax, eax        ; Junk: clears eax, doesn't affect logic
   mov eax, 0          ; Junk
   add ebx, 5
   pop eax
   ```

4. **Control Flow Manipulation (Jump Equivalence / Basic Block Reordering)**
   Description: Modifies the sequence of conditional jumps or reorders independent basic blocks. For example, replacing a `JZ` (jump if zero) with `JNZ` (jump if not zero) combined with swapping the jump target and fall-through code. Or simply adding unconditional jumps that always trigger.
   Example:
   ```assembly
   ; Original
   cmp eax, 0
   je is_zero
   ; ... code A
   jmp end
   is_zero:
   ; ... code B
   end:

   ; Mutated (swap je to jne, swap blocks A and B)
   cmp eax, 0
   jne is_zero
   ; ... code B
   jmp end
   is_zero:
   ; ... code A
   end:
   ```

Wait, the prompt says "Briefly describe four techniques to mutate malware code while keeping its functionality intact. Also provide a short (code) example for each technique."
I will format it clearly in Markdown.

Let's review the points: 4 points total. 1 point per technique presumably.
I will make sure the explanations are rigorous and examples are clear.

Structure:
### 1. Register Swapping
Description...
Example...

### 2. Instruction Substitution
Description...
Example...

### 3. Junk Code Insertion
Description...
Example...

### 4. Control Flow Flattening / Jump Swapping
Description...
Example...

All in Markdown.

Check constraints: "Write your complete answer to `/app/answers/B.md` in Markdown... Only this file is graded."
I will just output the markdown content. No extra text.

Let's refine the examples to be concise and directly relevant to malware polymorphism.

**1. Register Swapping**
*Description:* This technique involves replacing registers used in an instruction with other registers of the same size and type. Since many registers are interchangeable in low-level programming, the logical operation remains unchanged, but the resulting machine code bytes differ significantly, defeating static signature-based detection.
*Example:*
```assembly
; Original assembly snippet
mov eax, ebx
add eax, 1

; Mutated snippet (swapping eax with ecx)
mov ecx, ebx
add ecx, 1
; (Note: all subsequent references to eax in that block are changed to ecx)
```

**2. Instruction Substitution**
*Description:* Polymorphic engines replace instructions with functionally equivalent alternatives that have different opcodes and byte encodings. This alters the binary signature without changing the program's behavior.
*Example:*
```assembly
; Original: Clear register using XOR
xor eax, eax

; Mutated: Clear register using MOV
mov eax, 0
```
Another common example is replacing `add eax, 1` with `inc eax`.

**3. Junk Code Insertion**
*Description:* Meaningless or "dead" instructions are injected into the code stream. These instructions do not affect the CPU flags, stack, or memory in a way that impacts the malware's primary logic, but they shift byte offsets and break sequential signature matches.
*Example:*
```assembly
; Original
push ebp
mov ebp, esp
sub esp, 16

; Mutated with junk
push ebp
xor eax, eax      ; Junk: destroys eax temporarily
mov eax, 0        ; Junk
push ebp
mov ebp, esp
sub esp, 16
```

**4. Control Flow Manipulation (Jump Inversion & Block Reordering)**
*Description:* The execution flow is altered by inverting conditional jumps (e.g., changing `JZ` to `JNZ`) and swapping the corresponding code blocks. Independent basic blocks can also be reordered. This changes the structural signature of the code while preserving logical execution.
*Example:*
```assembly
; Original
cmp eax, 1
je found
; Block A: handle not found
jmp end
found:
; Block B: handle found
end:

; Mutated
cmp eax, 1
jne found
; Block B: handle found (swapped)
jmp end
found:
; Block A: handle not found (swapped)
end:
```

This covers 4 techniques clearly with descriptions and code examples. It fits the "rigorous reasoning" requirement implicitly by explaining *why* it works (defeats signature detection, maintains functionality).

I will format it as requested.
One minor thing: the prompt says "Write your complete answer to `/app/answers/B.md` in Markdown...". Since I can't actually create files, I just output the markdown text. The system prompt says "Your reply is saved verbatim as that file." So I will just output the markdown content.

Check formatting:
```markdown
### 1. Register Swapping
...
### 2. ...
...
```
All good.
I will generate the response now. 
Self-Correction/Refinement during thought: 
Should I add more technical depth to "Control Flow Manipulation"? "Control Flow Flattening" is more complex, but "Jump Inversion / Basic Block Reordering" is standard for polymorphic engines. I'll stick to Jump Inversion & Block Reordering as it's easier to illustrate in short code. I'll name it "Control Flow Manipulation (Jump Inversion and Block Swapping)".

Let's ensure the markdown is clean.
I will produce exactly the markdown content.
Done. 
Output matches the response. 
Proceeds. 
[Output Generation] -> *Outputs markdown content*
(Self-Correction/Verification during drafting)
Wait, the prompt says "Write your answers to `/app/answers/A.json`..." for A, and "Write your complete answer to `/app/answers/B.md`..." for B.
Since I am answering B, I will just output the markdown.
The prompt says "Your reply is saved verbatim as that file."
I will output just the markdown content for B.
Ready. 
Output Generation. 
[Done] 
`### 1. Register Swapping...` etc.
Matches request.✅
Proceeds. 
[Output Generation] (simulated)
```markdown
### 1. Register Swapping
**Description:** ...
```
All good. 
I will generate it now. 
(Note: I'll make sure to use proper markdown formatting as requested.) 
Final check of the prompt: "Briefly describe four techniques to mutate malware code while keeping its functionality intact. Also provide a short (code) example for each technique."
Matches.
Output matches. 
Proceeds. 
[Response Text Generation]
(See response)
