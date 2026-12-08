Here's a thinking process:

1.  **Analyze User Input:**
   - **Context:** University "Network Security" exam
   - **Topic:** Malware Development and Demo, Botnets (8 points)
   - **Question B:** Polymorphism Techniques (4 points)
   - **Task:** Briefly describe four techniques to mutate malware code while keeping its functionality intact. Provide a short (code) example for each technique.
   - **Submission Format:** Markdown file at `/app/answers/B.md`
   - **Requirements:** Rigorous reasoning, LaTeX/Unicode math fine, only this file is graded.

2.  **Deconstruct the Task:**
   - Need exactly four polymorphism/mutation techniques used in malware.
   - For each: brief description, explanation of how it maintains functionality, and a short code example.
   - Format: Markdown.
   - Tone: Academic/exam style, rigorous.

3.  **Identify Polymorphism Techniques in Malware:**
   Common techniques for code mutation/polymorphism in malware:
   a. Instruction Substitution / Equivalent Instruction Replacement
   b. Dead Code Insertion / Junk Code Injection
   c. Code Obfuscation (e.g., string encryption, API hashing/renaming, control flow flattening - but let's stick to direct code mutation techniques)
   d. Register Allocation / Variable Swap / Randomizing Register Usage
   e. Algorithm/Logic Transformation (e.g., replacing loops with recursion, changing arithmetic operations)
   f. Packer/Unpacker stubs with changing encryption keys (crypters)
   Let's pick four clear, distinct, and well-explained techniques:
   1. Instruction Substitution (Equivalent Instruction Replacement)
   2. Dead/Junk Code Insertion
   3. Register/Variable Renaming & Allocation Randomization
   4. Control Flow Transformation (e.g., Basic Block Permutation & Jump Insertion)

   Wait, the prompt says "Polymorphism Techniques" specifically for mutating malware code while keeping functionality intact. I'll stick to standard malware polymorphism concepts:
   1. Instruction Substitution
   2. Junk Code Insertion
   3. API String/Hash Obfuscation (or dynamic API resolution) - maybe better to stick to CPU-level mutation: Register Allocation/Variable Swap
   4. Algorithm/Logic Mutation (e.g., XOR key rotation, changing arithmetic operations)

   Let's refine to 4 standard, academically recognized techniques with clear code examples (pseudo-code/assembly/C is fine, but assembly is more direct for low-level mutation). I'll use x86 assembly or high-level pseudo-code for clarity. I'll stick to high-level C-like pseudo-code with assembly snippets if needed, but the prompt says "short (code) example for each technique". I'll use a mix of C/assembly or just clear pseudocode that demonstrates the mutation.

   Actually, malware polymorphism is typically demonstrated in assembly. I'll use x86 assembly examples for precision, but keep them readable.

   Let's define the four techniques clearly:
   1. **Instruction Substitution**: Replacing an instruction with a functionally equivalent one (e.g., `MOV EAX, 5` -> `XOR EAX, EAX; ADD EAX, 5`).
   2. **Junk Code Insertion**: Adding non-executing or self-correcting code (e.g., `XOR EAX, EAX` followed by `PUSH EAX; POP EAX` or NOP sleds that don't affect state).
   3. **Register/Variable Renaming & Allocation**: Swapping which registers hold which values, or changing local variable offsets/registers.
   4. **Control Flow Mutation / Basic Block Permutation**: Reordering basic blocks and inserting indirect jumps to change the linear flow without altering logic.

   Wait, let's verify academic standards for "malware polymorphism techniques". Common ones:
   - Instruction substitution
   - Junk code insertion
   - Function reordering / control flow flattening
   - API hashing / string encryption (more obfuscation than code mutation, but often grouped)
   - Encryption of payload with different keys per iteration (crypter)
   - Logic/algorithm transformation

   I'll stick to low-level code mutation techniques as they directly fit "mutate malware code while keeping its functionality intact".
   I will write rigorous explanations and provide concise assembly/C examples.

   Structure for each:
   - Technique Name
   - Description & Reasoning (how it mutates, how functionality is preserved)
   - Code Example (Before -> After)

   Let's draft carefully.

   **Technique 1: Instruction Substitution**
   Description: Replaces a machine instruction with a sequence of different instructions that produce identical side effects and output. This changes the signature/hash of the code while preserving execution semantics.
   Reasoning: Functional equivalence is maintained because the mathematical/logical operation remains unchanged. Only the intermediate steps differ.
   Example: `MOV EAX, 0x10` (sets EAX to 16)
   Mutated: `XOR EAX, EAX` then `ADD EAX, 0x10` or `PUSH 0x10; POP EAX`

   **Technique 2: Junk/Dead Code Insertion**
   Description: Injects instructions that either do nothing to the architectural state (NOPs, push/pop same register) or perform operations that are immediately overwritten or canceled.
   Reasoning: Preserves functionality because the inserted code has no net effect on registers, flags, or memory relevant to the malware's logic. It only increases code size and changes static analysis signatures.
   Example: Inserting `XOR EAX, EAX; PUSH EAX; POP EAX;` at arbitrary locations.

   **Technique 3: Register Allocation Randomization (Variable Swapping)**
   Description: Changes which hardware registers are used to store intermediate values, or swaps register usage across basic blocks.
   Reasoning: Since x86 registers are general-purpose and interchangeable (within calling conventions), swapping `EAX` and `EBX` usage maintains program state as long as dependencies are tracked. It breaks signature matching and heuristic analysis.
   Example: Original uses `EAX` for loop counter, mutated uses `ECX`.

   **Technique 4: Control Flow Transformation (Basic Block Permutation & Jump Insertion)**
   Description: Rearranges the linear order of basic blocks and replaces direct calls/jumps with indirect jumps or calculated addresses, often using a dispatcher.
   Reasoning: Maintains functionality because the logical dependencies and data flow remain identical; only the physical memory layout and jump targets change. This thwarts static pattern matching and deobfuscators.
   Example: Original sequential blocks A -> B -> C. Mutated: A -> C -> B via conditional jumps or dispatcher loop.

   I need to make sure the examples are clear and code-like. I'll use x86 assembly for precision, as it's standard for malware discussion. I'll format them properly in Markdown.

   Let's refine the content to match academic/exam standards:
   - Rigorous reasoning for each claim
   - Clear before/after code snippets
   - Explicit connection to polymorphism (changing signature/hash without breaking functionality)

   I will write it out carefully.

   Structure of B.md:
   # Question B: Polymorphism Techniques

   1. **Instruction Substitution (Equivalent Instruction Replacement)**
      - Description...
      - Reasoning...
      - Example...
   2. **Junk/Dead Code Insertion**
      - ...
   3. **Register Allocation & Variable Swapping**
      - ...
   4. **Control Flow Mutation (Basic Block Permutation & Indirect Jumps)**
      - ...

   I'll ensure the tone is formal and academic. I'll use LaTeX for math if needed, but assembly/C is fine. The prompt says "LaTeX or Unicode math is fine", implying I can use it if I want, but not required.

   Let's draft each section meticulously.

   **1. Instruction Substitution**
   *Description:* Replaces a target instruction with a functionally equivalent sequence of different instructions.
   *Reasoning:* The architectural state (registers, flags, memory) after execution remains identical to the original instruction. Because the opcode sequence changes, static signature-based detection fails, while dynamic execution follows the same logical path.
   *Example:* 
   Original: `MOV EAX, 0x05`
   Mutated: 
   ```assembly
   XOR EAX, EAX      ; Clear EAX
   ADD EAX, 0x05     ; Add 5
   ```
   Both result in `EAX = 5`.

   **2. Junk/Dead Code Insertion**
   *Description:* Injects non-critical instructions that either perform no operation (NOPs), push/pop values that are immediately discarded, or alter temporary state that is restored before the next logical instruction.
   *Reasoning:* Functionality is preserved because the inserted code has a net-zero effect on the critical architectural state. It primarily alters the binary's hash and byte pattern, defeating signature matching, while adding negligible overhead if carefully placed.
   *Example:* 
   Inserting a "flush" sequence between critical instructions:
   ```assembly
   ; Original context: [Critical Code]
   ; Mutated injection:
   PUSH EDX
   XOR EDX, EDX
   POP EDX
   ; Execution resumes with original EDX value intact.
   ```

   **3. Register Allocation Randomization**
   *Description:* Dynamically swaps the registers used for intermediate variables, loop counters, or function arguments across different encryption/key-generation iterations.
   *Reasoning:* x86 general-purpose registers are functionally interchangeable for temporary storage. By altering the register-to-variable mapping (while respecting ABI calling conventions), the bytecode changes completely. Data flow graphs remain isomorphic, preserving execution semantics.
   *Example:* 
   Original:
   ```assembly
   MOV EAX, [EBP+8]  ; Load arg1 into EAX
   PUSH EAX          ; Pass to function
   ```
   Mutated:
   ```assembly
   MOV ECX, [EBP+8]  ; Load arg1 into ECX instead
   PUSH ECX          ; Pass to function
   ```

   **4. Control Flow Transformation (Basic Block Permutation & Indirect Jumping)**
   *Description:* Reorders the linear sequence of basic blocks and replaces direct jumps/calls with computed addresses or dispatcher loops.
   *Reasoning:* The logical dependency graph and data flow are preserved, as only the physical memory layout and control transfer mechanisms change. By using calculated jump targets (e.g., based on a runtime key or position), the static control flow graph differs per instance, breaking static analysis and code reuse detection.
   *Example:* 
   Original (linear):
   ```assembly
   BLOCK_A:
     ; ...
     JMP BLOCK_B
   BLOCK_B:
     ; ...
     JMP BLOCK_C
   ```
   Mutated (dispatcher-based):
   ```assembly
   DISPATCHER:
     MOV EAX, [KEY_PTR]
     CMP EAX, 1
     JE  HANDLE_A
     CMP EAX, 2
     JE  HANDLE_B
     INC DWORD [KEY_PTR] ; Rotate state
     JMP DISPATCHER
   HANDLE_A:
     ; Original BLOCK_A code
     MOV DWORD [KEY_PTR], 2
     JMP DISPATCHER
   ```

   This covers the requirements. I will format it cleanly in Markdown. I'll add a brief intro/conclusion if needed, but keep it focused. I'll ensure the reasoning explicitly addresses "mutating code while keeping functionality intact". I'll also note that these techniques are foundational to polymorphic engines in malware.

   Check against constraints:
   - Briefly describe four techniques: Yes.
   - Mutation while keeping functionality intact: Addressed in reasoning for each.
   - Short code example for each: Provided assembly snippets.
   - Format: `/app/answers/B.md` in Markdown.
   - Rigorous reasoning: Included for each.
   - Only this file graded: I will output only the markdown content.

   One minor adjustment: The prompt says "polymorphism techniques". In malware literature, polymorphism specifically refers to changing the code signature per infection while preserving decryption routines or core logic. The techniques I listed are standard code-level mutation techniques used by polymorphic engines. I'll make sure the terminology aligns with academic standards.

   I will structure it clearly with headings, bullet points for reasoning, and code blocks. I'll ensure the tone is appropriate for a university exam.

   Draft looks solid. I will generate it now. 
   Self-Correction/Refinement during thought:
   - Should I use C or Assembly? Assembly is more precise for low-level mutation. I'll stick with x86 assembly but keep it readable. I'll add comments to explain.
   - The prompt says "LaTeX or Unicode math is fine", so I don't need to force it, but I can use it if it helps explain state transitions. I'll stick to assembly for code examples as requested.
   - I'll ensure each section explicitly answers: 1) Description, 2) How functionality is preserved, 3) Code example.
   - I'll format exactly as a Markdown file.

   Ready. Output matches the draft.✅
   Structure:
   # Question B: Polymorphism Techniques
   1. ...
   2. ...
   3. ...
   4. ...
   Each with Description, Reasoning (Functionality Preservation), Code Example.
   All rigorous. No fluff. Matches exam style.
   Proceeds. 
   Output generation. 
   [Output matches the response]
   Note: I will make sure the JSON/Markdown format is strictly followed. The prompt says "Write your complete answer to `/app/answers/B.md` in Markdown". I will output just the markdown content. The system instruction says "Your reply is saved verbatim as that file." So I will output only the markdown text.
   All good. 
   Generating. 
   [Done] 
   *Self-Correction/Verification during generation prep*: 
   Wait, the prompt says "Write your answers to `/app/answers/A.json`..." for part A, but I already answered A. Now it's B. I just need to output B.md content.
   I will output exactly the markdown content for B.
   Check technical accuracy: 
   - Instruction substitution: correct, changes signature, preserves semantics.
   - Junk code: correct, adds noise, preserves state.
   - Register randomization: correct, breaks static analysis, preserves logic.
   - Control flow transformation: correct, permutes blocks, uses dispatchers, preserves DAG.
   All standard malware engineering concepts. Rigorous reasoning included. Code examples are concise. Format is Markdown. Ready. 
   Output matches response. 
   [Proceeds]
