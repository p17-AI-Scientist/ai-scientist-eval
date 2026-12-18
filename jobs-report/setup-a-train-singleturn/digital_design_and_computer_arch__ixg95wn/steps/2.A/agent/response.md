

## Register Mapping
- `$1` ↔ `ECX` (byte count)
- `$2` ↔ `ESI` (source pointer)
- `$3` ↔ `EDI` (destination pointer)
- `$4` → Temporary register for intermediate byte storage

## MIPS Assembly Code
```mips
REP_MOVSB:
    beq   $1, $zero, EXIT    # If ECX is 0, REP prefix is a no-op
LOOP:
    lb    $4, 0($2)          # Load byte from source address (ESI)
    sb    $4, 0($3)          # Store byte to destination address (EDI)
    addi  $2, $2, 1          # Increment source pointer
    addi  $3, $3, 1          # Increment destination pointer
    addi  $1, $1, -1         # Decrement byte count
    bne   $1, $zero, LOOP    # Branch to LOOP if count is not zero
EXIT:
```

## Rigorous Reasoning
1. **Functional Equivalence**: The x86 `REP MOVSB` instruction performs a loop: copy one byte from `[ESI]` to `[EDI]`, increment both pointers, decrement `ECX`, and repeat while `ECX > 0`. The MIPS implementation exactly mirrors this control flow and data movement.
2. **Zero-Count Handling**: In x86, a `REP` prefix with `ECX = 0` executes the instruction zero times. The initial `beq $1, $zero, EXIT` guarantees that if `ECX` starts at zero, the loop body is bypassed entirely. This prevents spurious memory accesses and ensures the pointers remain unchanged when the copy count is zero, matching x86 semantics.
3. **ISA Constraints & Code Size Minimisation**: MIPS is a load-store architecture; it lacks memory-to-memory instructions and auto-increment addressing modes. Consequently:
   - A temporary register (`$4`) is mandatory to bridge the `lb` (load byte) and `sb` (store byte) operations.
   - Pointers must be explicitly incremented using `addi $reg, $reg, 1` for both source and destination.
   - The loop counter must be explicitly decremented with `addi $1, $1, -1`.
   This yields a 6-instruction loop body, which is the theoretical minimum for byte-wise copying on MIPS given its fixed 32-bit instruction encoding and register file design. Any attempt to reduce instructions further would require hardware features (like auto-increment or multi-register stores) that MIPS does not provide.
4. **Register Discipline**: The mapping strictly adheres to the problem statement (`$1`, `$2`, `$3`). Using `$4` as a scratch register avoids overwriting saved/callee-saved registers or the return address, preserving standard calling convention integrity should this snippet be inlined into a larger routine.