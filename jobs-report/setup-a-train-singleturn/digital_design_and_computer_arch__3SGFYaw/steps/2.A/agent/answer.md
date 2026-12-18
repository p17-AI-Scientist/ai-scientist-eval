## MIPS implementation of **REP MOVSB**

### Register mapping (as given)

| x86 register | Role                | MIPS register used |
|--------------|---------------------|--------------------|
| **ECX**      | byte count (`cnt`) | **$1**             |
| **ESI**      | source pointer      | **$2**             |
| **EDI**      | destination pointer | **$3**             |
| –            | temporary byte      | **$4** (caller‑saved) |
| –            | zero constant       | **$0** (hard‑wired zero) |

### Code (minimal size)

```mips
# -------------------------------------------------
#  REP MOVSB  –  copy $1 bytes from [$2] to [$3]
#  $1 = count (ECX), $2 = src (ESI), $3 = dst (EDI)
# -------------------------------------------------
    beq   $1, $zero, done          # if count == 0, skip loop

loop:
    lbu   $4, 0($2)                # load one byte from source
    sb    $4, 0($3)                # store it to destination
    addiu $2, $2, 1                # src++  (ESI++)
    addiu $3, $3, 1                # dst++  (EDI++)
    addiu $1, $1, -1               # count-- (ECX--)
    bne   $1, $zero, loop          # repeat while count ≠ 0
    nop                            # branch delay slot (no‑op)

done:
    # (no return value required – the registers hold the final state)
```

### Reasoning

1. **Loop termination** – `beq $1,$zero,done` skips the whole loop when the repeat count is zero, exactly matching the semantics of the REP prefix.

2. **Byte transfer** –  
   * `lbu $4,0($2)` loads an *unsigned* byte from the source address (`ESI`).  
   * `sb  $4,0($3)` stores that byte at the destination address (`EDI`).  
   The pair implements the “move‑byte” part of `MOVSB`.

3. **Pointer increment** – `addiu $2,$2,1` and `addiu $3,$3,1` emulate the automatic post‑increment of `ESI` and `EDI` after each byte copy.

4. **Count decrement** – `addiu $1,$1,-1` reduces the repeat counter, reproducing the implicit `ECX--` performed by the REP prefix.

5. **Loop control** – `bne $1,$zero,loop` repeats the body while `ECX` is still non‑zero. The following `nop` occupies the branch delay slot, keeping the instruction count minimal (no extra useful instruction can be safely placed there without changing program state).

6. **Register usage** – Only caller‑saved registers ($1‑$4) are touched, satisfying the MIPS calling convention without needing to save/restore callee‑saved registers.

The routine therefore copies exactly `$1` bytes from the memory region beginning at `$2` to the region beginning at `$3`, mirroring the behaviour of the x86 `REP MOVSB` instruction while using the smallest reasonable amount of MIPS code.
