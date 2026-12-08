

# Question B: Polymorphism Techniques

Polymorphic malware mutates its code signature across infections while preserving execution semantics. The following four techniques are standard in polymorphic engine design. Each description includes the mutation mechanism, rigorous reasoning for functional preservation, and a concise code example.

---

### 1. Instruction Substitution (Equivalent Instruction Replacement)
**Description:** Replaces a target machine instruction with a functionally equivalent sequence of different opcodes.

**Reasoning for Functional Preservation:** The architectural state (register values, CPU flags, and memory side-effects) after the instruction sequence executes is mathematically identical to the original single instruction. Because only the opcode byte sequence changes, static signature matching and hash-based detection fail. Dynamic execution follows the exact same logical path, preserving malware functionality with negligible overhead when sequences are short.

**Code Example (x86):**
```assembly
; Original: Load immediate value 5 into EAX
MOV EAX, 5

; Mutated: Zero-then-add sequence
XOR EAX, EAX    ; EAX = 0
ADD EAX, 5      ; EAX = 5
```
Both sequences leave `EAX = 5` upon completion, but the binary footprint changes completely.

---

### 2. Junk/Dead Code Insertion
**Description:** Injects instructions that perform no meaningful operation on the critical architectural state, or that temporarily modify state and immediately restore it.

**Reasoning for Functional Preservation:** The injected code is designed to be state-neutral. Operations like `PUSH reg / POP reg`, `XOR reg, reg`, or carefully placed `NOP` sleds do not alter registers, flags, or memory locations that the malware's core logic depends on. This technique primarily increases code entropy and size, defeating signature matching and heuristic analysis, while maintaining 100% functional equivalence.

**Code Example (x86):**
```assembly
; Context: Original critical operation
CMP EBX, 0x10
JE  CRITICAL_BRANCH

; Mutated injection (state-neutral buffer)
PUSH ECX
XOR ECX, ECX
POP ECX          ; Restores ECX to pre-injection state
CMP EBX, 0x10    ; Execution resumes identically
JE  CRITICAL_BRANCH
```
The `PUSH`/`XOR`/`POP` triplet alters `ECX` temporarily but restores it before the next logical dependency, ensuring control flow and data state remain unchanged.

---

### 3. Register Allocation & Variable Swapping
**Description:** Dynamically changes which hardware registers hold intermediate values, loop counters, or function arguments across different infection iterations.

**Reasoning for Functional Preservation:** x86 general-purpose registers are functionally interchangeable for temporary storage. By permuting register-to-variable mappings (e.g., using `ECX` instead of `EAX` for a counter), the emitted bytecode differs significantly. As long as data dependencies and ABI calling conventions are respected, the program's data flow graph remains isomorphic. This breaks static analysis and register-based heuristics without altering execution semantics.

**Code Example (x86):**
```assembly
; Original: Pass first argument via EAX
MOV EAX, [EBP+8]
PUSH EAX
CALL LoadLibraryA

; Mutated: Pass first argument via ECX
MOV ECX, [EBP+8]
PUSH ECX
CALL LoadLibraryA
```
Both sequences correctly pass the argument on the stack and call the API. Only the register allocation differs, mutating the code signature while preserving functionality.

---

### 4. Control Flow Transformation (Basic Block Permutation & Dispatcher Injection)
**Description:** Reorders the linear sequence of basic blocks and replaces direct jumps/calls with computed addresses managed by a runtime dispatcher.

**Reasoning for Functional Preservation:** The logical dependency DAG (Directed Acyclic Graph) of the malware remains intact; only the physical memory layout and control transfer instructions change. By routing execution through a dispatcher that calculates jump targets based on a rotating key or positional counter, the static control flow graph changes per instance. This thwarts code-reuse detection and deobfuscation tools while guaranteeing that each block executes exactly once in a semantically equivalent order.

**Code Example (x86):**
```assembly
; Original linear flow
BLOCK_A:
  ; ... logic ...
  JMP BLOCK_B
BLOCK_B:
  ; ... logic ...
  JMP BLOCK_C

; Mutated dispatcher-based flow
DISPATCH_LOOP:
  MOV EAX, [POS_COUNTER]
  CMP EAX, 0
  JE  EXEC_A
  CMP EAX, 1
  JE  EXEC_B
  CMP EAX, 2
  JE  EXEC_C
  INC DWORD [POS_COUNTER]
  JMP DISPATCH_LOOP

EXEC_A:
  ; Original BLOCK_A code
  MOV DWORD [POS_COUNTER], 1
  JMP DISPATCH_LOOP
EXEC_B:
  ; Original BLOCK_B code
  MOV DWORD [POS_COUNTER], 2
  JMP DISPATCH_LOOP
; EXEC_C similarly restores counter and exits or loops
```
Execution order is functionally equivalent, but the static control flow graph is randomized, preserving malware behavior while breaking signature and pattern matching.

---

*Note: In practice, polymorphic engines combine these techniques at the assembler/linker level, often paired with encryption/decryption stubs to ensure that each infection produces a unique binary with identical runtime behavior.*