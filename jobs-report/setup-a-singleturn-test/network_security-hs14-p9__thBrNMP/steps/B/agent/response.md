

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