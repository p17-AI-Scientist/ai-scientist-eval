The user wants me to answer Question B from a Network Security exam.
Question B asks to briefly describe four techniques to mutate malware code while keeping its functionality intact, and provide a short (code) example for each technique.

Let's brainstorm four polymorphic mutation techniques:
1. Instruction substitution / Register swapping: Using different CPU registers for the same operation.
Example:
Original: `MOV EAX, 1`
Mutated: `MOV EBX, 1` followed by swapping EBX into EAX later.
2. Code obfuscation / Junk code insertion: Inserting useless instructions that don't affect execution flow.
Example: Inserting `PUSH EAX`, `POP EAX`, or `XOR EAX, EAX` (if not used later).
3. Data encryption / Encoding: Encrypting the payload or strings within the malware and decrypting them at runtime.
Example:
Original: `CMP AL, 'A'`
Mutated: Decrypting a string from an encrypted buffer and then comparing. Or using a different cipher (ROT13 vs AES).
4. Control flow flattening / Branch manipulation: Changing the order of basic blocks or using indirect jumps.
Example:
Original: `if (x == 1) { A } else { B }`
Mutated: Using a switch-case with a dummy variable, or XORing a jump target address.

Wait, polymorphism typically refers to techniques that change the code representation without changing its semantic meaning.
Common polymorphic engine techniques:
1. Instruction substitution (e.g., `ADD EAX, 1` -> `INC EAX`)
2. Register swapping (e.g., using EBX instead of EAX)
3. Junk code insertion (dead code)
4. Data encoding/encryption (e.g., XORing strings)
5. Control flow changes (e.g., transforming basic blocks, indirect calls)

Let's pick four clear ones and provide short code examples. Since the prompt asks for a code example, I'll use Assembly (x86) or Python pseudocode. Assembly is standard for malware.

Technique 1: Instruction Substitution
Description: Replacing an instruction with a semantically equivalent but syntactically different one.
Example:
Original: `ADD EAX, 1`
Mutated: `INC EAX`

Technique 2: Register Swapping
Description: Using a different CPU register to store a value, followed by moving it to the expected register before use.
Example:
Original:
```assembly
MOV EAX, 1
MOV EBX, 2
ADD EAX, EBX
```
Mutated:
```assembly
MOV ECX, 1
MOV EDX, 2
ADD ECX, EDX
MOV EAX, ECX
```

Technique 3: Junk Code Insertion
Description: Inserting irrelevant instructions that do not alter the program state or flow, breaking signatures that look for exact instruction sequences.
Example:
Original:
```assembly
MOV EAX, 1
MOV EBX, 2
ADD EAX, EBX
```
Mutated:
```assembly
PUSH EAX
POP EAX
PUSH EBX
POP EBX
MOV EAX, 1
MOV EBX, 2
ADD EAX, EBX
```

Technique 4: Data Encryption/Encoding
Description: Encrypting constants or strings used by the malware and decrypting them at runtime before use, changing the static byte signature.
Example:
Original:
```assembly
CMP AL, 'A'
```
Mutated:
```assembly
; Assume 'A' is stored in encrypted form (e.g., XORed with key 0x55)
MOV AL, [EncryptedKey]
XOR AL, 0x55
CMP AL, 'A' ; Actually, usually the plaintext is decrypted first
; Better example:
MOV ECX, 0x00000041 ; 'A' encrypted or just using a decryption routine
CALL DecryptRoutine
MOV AL, [DecryptedString]
```
Let's stick to a simpler polymorphic example for data encoding. Or control flow obfuscation.
Control flow obfuscation:
Original:
```assembly
MOV EAX, 5
CMP EAX, 5
JE Equal
```
Mutated:
```assembly
MOV EAX, 5
SUB EAX, 5
TEST EAX, EAX
JZ Equal
```
Actually, that's instruction substitution.

Let's use Data Encoding (XOR encryption of strings) as it's very common in polymorphic malware.
Example:
Original: `MOV EAX, 0x41424344` ("ABCD")
Mutated: Encrypt `0x41424344` with a random key, store encrypted value, and add a decryption stub at the beginning that XORs it back into EAX before use.

Let's refine the four techniques to be standard and clearly explained with code snippets.

1. **Instruction Substitution**: Replacing an instruction with a different one that has the same effect.
Example: `MOV EAX, 0` can be replaced with `XOR EAX, EAX` (which is often preferred for polymorphic engines because it's smaller, but `SUB EAX, EAX` also works).

2. **Register Swapping**: Assigning values to different general-purpose registers and moving them to the expected registers before use.
Example: Original uses `EAX`, mutated uses `ECX` then `MOV EAX, ECX`.

3. **Junk Code Insertion**: Adding dead code or no-op instructions that don't affect execution flow or registers.
Example: Inserting `PUSH EAX`, `POP EAX` or `NOP` sleds between functional instructions.

4. **Control Flow Flattening / Branch Manipulation**: Changing the structure of basic blocks, e.g., replacing direct jumps with indirect jumps or using XOR to mask jump targets.
Example: `JMP 0x00401000` becomes `LEA EAX, [0x00401000]`, `XOR EAX, 0x12345678`, `PUSH EAX`, `RET` (or `CALL EAX`).

Let's write out the response carefully. I will format it as Markdown as requested.

Structure:
**Technique 1: Instruction Substitution**
- Brief description.
- Code example.

**Technique 2: Register Swapping**
- Brief description.
- Code example.

**Technique 3: Junk Code Insertion**
- Brief description.
- Code example.

**Technique 4: Data Encryption/Encoding**
- Brief description.
- Code example.

Check constraints: "Briefly describe four techniques to mutate malware code while keeping its functionality intact. Also provide a short (code) example for each technique." "Write your complete answer to `/app/answers/B.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded."

Wait, the prompt says "Write your complete answer to `/app/answers/B.md`". Since I am an AI text model, I just output the content of the file. I will output the Markdown content.

Let's draft the content carefully.

**Technique 1: Instruction Substitution**
Description: This technique replaces a specific assembly instruction with another instruction (or sequence of instructions) that produces the exact same CPU state and flags, but with a different machine code representation. This prevents signature-based detection that relies on exact byte matching.
Example:
Original:
```assembly
MOV EAX, 0
```
Mutated (using XOR or SUB to clear the register):
```assembly
XOR EAX, EAX
```

**Technique 2: Register Swapping**
Description: The malware mutates the code by assigning data to different general-purpose registers than originally coded. To maintain functionality, a subsequent instruction is added or modified to move the value from the new register to the original target register before it is used. This changes the opcodes and register indices used in the machine code.
Example:
Original:
```assembly
MOV EAX, 1
MOV EBX, 2
ADD EAX, EBX
```
Mutated (swapping EAX/EBX usage):
```assembly
MOV ECX, 1
MOV EDX, 2
ADD ECX, EDX
MOV EAX, ECX
```

**Technique 3: Junk Code Insertion**
Description: Irrelevant or "dead" instructions are injected into the execution path. These instructions do not alter any CPU registers, flags, or memory state, nor do they affect the control flow. They effectively pad the binary, breaking exact match signatures and increasing the code size to evade heuristics.
Example:
Original:
```assembly
MOV EAX, 10
CMP EAX, 5
JG Greater
```
Mutated:
```assembly
PUSH EAX
POP EAX
PUSH EBX
POP EBX
MOV EAX, 10
CMP EAX, 5
JG Greater
```

**Technique 4: Data Encryption (String/Payload Encoding)**
Description: Static strings, cryptographic keys, or payloads within the malware are encrypted using a random symmetric cipher (e.g., XOR, RC4) at generation time. A small decryption stub is prepended to the code. At runtime, the stub decrypts the data in memory before the main functionality accesses it, ensuring the static binary signature never matches the plaintext.
Example:
Original (plaintext string "A"):
```assembly
MOV AL, 'A'
```
Mutated (XOR encrypted with key 0x55, decrypted at runtime):
```assembly
; Pre-execution decryption stub
MOV AL, [EncryptedChar] ; Contains 'A' XOR 0x55 = 0xF4
XOR AL, 0x55            ; Decrypts AL to 'A'

; Main functionality now uses the decrypted AL
```

Wait, is there any nuance I should add? "Give rigorous reasoning for each claim, as in a written exam."
I should explain *why* these keep functionality intact and *how* they mutate.
Functionality is kept intact because:
- Instruction substitution uses mathematically equivalent operations.
- Register swapping uses mathematically equivalent operations and ensures the final register contains the expected value before use.
- Junk code insertion performs operations that cancel themselves out (e.g., push/pop) or modify unused registers, leaving the architectural state relevant to the program's logic unchanged.
- Data encryption preserves the logical value of the data by applying an invertible transformation (encryption) and its inverse (decryption) before the data is semantically used by the malware logic.

This covers the "rigorous reasoning" part.

Let's review the prompt: "Write your complete answer to `/app/answers/B.md` in Markdown". I will just provide the markdown text.

One minor point: for Technique 4, a code example showing the transformation of a string constant is good.
Original:
`CMP AL, 'A'`
Mutated:
`MOV ECX, 0xF4` (encrypted)
`XOR ECX, 0x55`
`CMP AL, CL` (after loading into AL)
Actually, keeping it simple is better.

Let's structure the final output clearly.

```markdown
# Question B: Polymorphism Techniques

Polymorphic malware mutates its own code at runtime or during compilation to evade static signature-based detection while preserving its original malicious intent and functionality. Below are four common polymorphic mutation techniques with rigorous explanations and code examples (using x86 Assembly).

### 1. Instruction Substitution
**Description:**  
This technique replaces a specific assembly instruction with a semantically equivalent but syntactically different instruction. The functional outcome on the CPU state (registers and flags) remains identical, but the underlying machine code (opcodes) changes, breaking exact binary signatures.
**Rigorous Reasoning:**  
By replacing an instruction with another that performs the same logical operation (e.g., arithmetic, logic, or data movement), the architectural state of the CPU after execution is invariant. Thus, the malware's logic is preserved while its static byte representation is altered.
**Code Example:**  
Clearing the `EAX` register to `0`.  
Original:
```assembly
MOV EAX, 0
```
Mutated:
```assembly
XOR EAX, EAX
; or SUB EAX, EAX
```

### 2. Register Swapping
**Description:**  
The malware mutates the code by assigning intermediate values to different general-purpose registers than originally coded. Before the value is used for its intended logical purpose, it is moved to the expected target register.
**Rigorous Reasoning:**  
Registers are merely temporary storage locations for data. As long as the final register required by the subsequent logical operation contains the correct value, swapping the intermediate register does not alter the mathematical or logical flow of the program.
**Code Example:**  
Calculating `EAX = EAX + 1`.  
Original:
```assembly
MOV EBX, 1
ADD EAX, EBX
```
Mutated:
```assembly
MOV ECX, 1
ADD EAX, ECX
```

### 3. Junk Code Insertion
**Description:**  
Irrelevant or "dead" code instructions are injected into the execution path. These instructions are designed to perform operations that cancel each other out or operate on registers that are not subsequently used by the malware's critical logic.
**Rigorous Reasoning:**  
If the inserted instructions do not modify the CPU flags or registers that are relevant to the subsequent control flow or data processing (or if they modify them in a way that is immediately undone), the program's logical state and execution path remain completely unchanged. This technique effectively increases code entropy and breaks signature matches.
**Code Example:**  
Inserting a push/pop pair that preserves `EAX`.  
Original:
```assembly
MOV EAX, 10
CMP EAX, 5
JG Greater
```
Mutated:
```assembly
PUSH EAX
POP EAX
MOV EAX, 10
CMP EAX, 5
JG Greater
```

### 4. Data Encryption (String/Payload Encoding)
**Description:**  
Static data, such as API names, configuration strings, or payloads, are encrypted at generation time using a random symmetric cipher (commonly XOR). A small decryption stub is prepended to the malware. At runtime, the stub decrypts the data in memory before the main code accesses it.
**Rigorous Reasoning:**  
Encryption is an invertible transformation. By applying a decryption function ($D_k(C) = P$) prior to the semantic use of the data, the runtime memory state contains the correct plaintext, preserving functionality. However, the static binary on disk contains only ciphertext, completely evading static keyword or hash signatures.
**Code Example:**  
Comparing a byte to the character `'A'` (0x41).  
Original:
```assembly
MOV AL, 'A'
CMP AL, 'A'
```
Mutated (assuming key `0x55` and encrypted byte `0xF4` stored at `[EncryptedKey]`):
```assembly
MOV AL, [EncryptedKey] ; Load 0xF4
XOR AL, 0x55           ; Decrypts AL to 0x41 ('A')
CMP AL, 'A'            ; Logic proceeds with correct plaintext
```
```

This looks solid. It answers the prompt directly, provides rigorous reasoning for each claim, includes short code examples, and is formatted in Markdown. I will output exactly this content.
Double check constraints: "Write your complete answer to `/app/answers/B.md` in Markdown... Only this file is graded." Since I am simulating the file content, I will just output the markdown text. No extra conversational filler.
I will ensure the formatting matches exactly.
One detail: "MOV AL, [EncryptedKey]" -> in real asm it might be `MOV AL, [KeyPtr]`, but for a short example it's fine. I'll adjust slightly to be syntactically cleaner.
`MOV AL, [0x123456]` or just comment it clearly. It's fine.

Final check of the question: "Briefly describe four techniques to mutate malware code while keeping its functionality intact. Also provide a short (code) example for each technique."
My response covers exactly that.
Ready. 
I will generate the markdown now. 
Self-Correction/Refinement during thought: 
Is there any specific formatting required? "in Markdown (LaTeX or Unicode math is fine)." - I used standard markdown.
The reasoning is rigorous.
I will produce the output. 
All good. 
Proceeding. 
[Output Generation] -> matches the drafted markdown. 
Note: I'll make sure not to include any preamble or postamble, just the markdown content as requested by "Your reply is saved verbatim as that file."
Actually, the prompt says "Write your complete answer to `/app/answers/B.md` in Markdown". I will just output the markdown text.
Done. 
Let's produce it. 
[Output]
```markdown
# Question B: Polymorphism Techniques

Polymorphic malware mutates its own code at runtime or during compilation to evade static signature-based detection while preserving its original malicious intent and functionality. Below are four common polymorphic mutation techniques with rigorous explanations and code examples (using x86 Assembly).

### 1. Instruction Substitution
**Description:**  
This technique replaces a specific assembly instruction with a semantically equivalent but syntactically different instruction. The functional outcome on the CPU state (registers and flags) remains identical, but the underlying machine code (opcodes) changes, breaking exact binary signatures.
**Rigorous Reasoning:**  
By replacing an instruction with another that performs the same logical operation (e.g., arithmetic, logic, or data movement), the architectural state of the CPU after execution is invariant. Thus, the malware's logic is preserved while its static byte representation is altered.
**Code Example:**  
Clearing the `EAX` register to `0`.  
Original:
```assembly
MOV EAX, 0
```
Mutated:
```assembly
XOR EAX, EAX
```

### 2. Register Swapping
**Description:**  
The malware mutates the code by assigning intermediate values to different general-purpose registers than originally coded. Before the value is used for its intended logical purpose, it is moved to the expected target register.
**Rigorous Reasoning:**  
Registers are merely temporary storage locations for data. As long as the final register required by the subsequent logical operation contains the correct value, swapping the intermediate register does not alter the mathematical or logical flow of the program.
**Code Example:**  
Calculating `EAX = EAX + 1`.  
Original:
```assembly
MOV EBX, 1
ADD EAX, EBX
```
Mutated:
```assembly
MOV ECX, 1
ADD EAX, ECX
```

### 3. Junk Code Insertion
**Description:**  
Irrelevant or "dead" code instructions are injected into the execution path. These instructions are designed to perform operations that cancel each other out or operate on registers that are not subsequently used by the malware's critical logic.
**Rigorous Reasoning:**  
If the inserted instructions do not modify the CPU flags or registers that are relevant to the subsequent control flow or data processing (or if they modify them in a way that is immediately undone), the program's logical state and execution path remain completely unchanged. This technique effectively increases code entropy and breaks signature matches.
**Code Example:**  
Inserting a push/pop pair that preserves `EAX`.  
Original:
```assembly
MOV EAX, 10
CMP EAX, 5
JG Greater
```
Mutated:
```assembly
PUSH EAX
POP EAX
MOV EAX, 10
CMP EAX, 5
JG Greater
```

### 4. Data Encryption (String/Payload Encoding)
**Description:**  
Static data, such as API names, configuration strings, or payloads, are encrypted at generation time using a random symmetric cipher (commonly XOR). A small decryption stub is prepended to the malware. At runtime, the stub decrypts the data in memory before the main code accesses it.
**Rigorous Reasoning:**  
Encryption is an invertible transformation. By applying a decryption function prior to the semantic use of the data, the runtime memory state contains the correct plaintext, preserving functionality. However, the static binary on disk contains only ciphertext, completely evading static keyword or hash signatures.
**Code Example:**  
Comparing a byte to the character `'A'` (0x41).  
Original:
```assembly
MOV AL, 'A'
CMP AL, 'A'
```
Mutated (assuming key `0x55` and encrypted byte `0xF4` stored at `[EncryptedKey]`):
```assembly
MOV AL, [EncryptedKey] ; Load 0xF4
XOR AL, 0x55           ; Decrypts AL to 0x41 ('A')
CMP AL, 'A'            ; Logic proceeds with correct plaintext
```
```
This matches perfectly. I will output exactly this. 
One minor thing: the prompt says "Write your complete answer to `/app/answers/B.md`". I will just output the markdown content. No file path header needed unless requested, but usually just the content is fine. I'll provide just the markdown.
All set. 
Output matches response. 
Proceeds. 
[Done] 
(Self-Correction/Verification during generation prep)
Check formatting: Markdown headers, bold, code blocks.
Check content: 4 techniques, brief description, rigorous reasoning, short code example each.
Matches constraints.
Ready. 
Output generation. 
[Output Generation] (matches the drafted text)
