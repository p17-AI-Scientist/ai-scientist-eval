

### 1. Register Swapping
**Description:** This technique replaces registers used in an instruction with other registers of the same size and type. Since x86 architectures allow many registers to be used interchangeably for general-purpose operations, the logical result remains identical. However, changing which register holds the intermediate or final value alters the machine code bytes, effectively changing the binary signature while preserving functionality.
**Code Example:**
```assembly
; Original Code
mov eax, ebx
add eax, 0x4

; Mutated Code (swapping eax with ecx)
mov ecx, ebx
add ecx, 0x4
; (Note: all subsequent references to eax in that basic block are updated to ecx)
```

### 2. Instruction Substitution
**Description:** Polymorphic engines scan for instructions and replace them with functionally equivalent alternatives that have different opcodes and byte encodings. This breaks static signature-based antivirus detection by altering the raw bytes of the payload without changing the CPU's execution path or outcomes.
**Code Example:**
```assembly
; Original: Clear a register using XOR
xor eax, eax

; Mutated: Clear a register using MOV
mov eax, 0

; Alternative mutation:
; add eax, 1  ->  inc eax
```

### 3. Junk Code Insertion
**Description:** Meaningless or "dead" instructions are injected into the code stream. These instructions do not affect critical CPU flags, the stack, or memory states that the malware relies on. Their primary purpose is to shift byte offsets, increase the payload size slightly, and break sequential pattern-matching used by traditional signatures.
**Code Example:**
```assembly
; Original Code
push ebp
mov ebp, esp
sub esp, 16

; Mutated Code (with junk inserted)
push ebp
xor eax, eax      ; Junk: destroys eax temporarily
mov eax, 0        ; Junk
push ebp
mov ebp, esp
sub esp, 16
```

### 4. Control Flow Manipulation (Jump Inversion & Block Reordering)
**Description:** The execution flow is structurally altered by inverting conditional jumps (e.g., swapping `JZ` with `JNZ`) and swapping the corresponding code blocks. Independent basic blocks can also be reordered. This changes the control flow graph (CFG) signature seen by heuristic scanners, yet the logical execution path and final outcome remain exactly the same.
**Code Example:**
```assembly
; Original
cmp eax, 1
je found
; Block A: Handle not found
jmp end
found:
; Block B: Handle found
end:

; Mutated (inverted jump and swapped blocks)
cmp eax, 1
jne found
; Block B: Handle found (swapped)
jmp end
found:
; Block A: Handle not found (swapped)
end:
```