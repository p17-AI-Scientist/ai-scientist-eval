**Answer to Question 2.D**

The MIPS routine we wrote for **REP MOVSB** in part 2.A (using the register mapping `$1 ← ECX`, `$2 ← ESI`, `$3 ← EDI`) was essentially the following minimal loop:

```mips
    beq   $1, $zero, end          # if count == 0, skip the loop
    nop                           # branch delay slot (no useful work)

loop:
    lbu   $4, 0($2)               # load a byte from [ESI]
    sb    $4, 0($3)               # store it to   [EDI]
    addiu $2, $2, 1               # ESI  ← ESI  + 1
    addiu $3, $3, 1               # EDI  ← EDI  + 1
    addiu $1, $1, -1              # ECX  ← ECX  - 1
    bne   $1, $zero, loop         # repeat while ECX ≠ 0
    nop                           # branch delay slot

end:
    # (function return follows)
```

Only the first three lines are executed when `ECX = 0` (i.e., `$1 = $zero`).  
The loop body is never entered because the branch `beq $1,$zero,end` evaluates true immediately.

In a classic 5‑stage MIPS pipeline **every instruction, including the instruction in the branch‑delay slot, is executed**. Therefore the total number of instructions that run for the given register state is:

| Instruction | Executed? | Reason |
|-------------|-----------|--------|
| `beq $1,$zero,end` | **yes** | tests the zero count |
| `nop` (delay slot) | **yes** | the delay‑slot instruction is always performed |
| all remaining instructions (`lbu`, `sb`, `addiu …`, `bne`, second `nop`) | **no** | loop body is skipped because the branch is taken |

Hence **only two instructions are executed**.

---

### Summary

- **Number of MIPS instructions executed:** **2** (`beq` + its delay‑slot `nop`).  
- The loop body (5 + 1 instructions) is never entered because the count (`ECX`) is zero.  

This contrasts with part 2.C, where a non‑zero count caused the loop body to be executed once per byte copied. Here the zero count eliminates all those iterations, leaving only the branch and its inevitable delay‑slot instruction.
