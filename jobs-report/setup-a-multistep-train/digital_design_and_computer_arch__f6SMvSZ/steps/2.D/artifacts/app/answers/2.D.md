**/app/answers/2.D.md**

---

### Register state relevant to the MIPS routine  

| MIPS register | x86 register | Value (hex) |
|---------------|--------------|-------------|
| `$1`          | `ECX`        | `0x00000000` |
| `$2`          | `ESI`        | `0xdecaffff` |
| `$3`          | `EDI`        | `0xdeaddeed` |

All other registers are irrelevant for the copy loop.

---

## Execution of the MIPS code from **2.A** with `ECX = 0`

Recall the (minimal) code we wrote:

```mips
bgtz   $1, Lcopy      # 1
jr     $ra            # 2

Lcopy:
    lb   $t0, 0($2)   # 3
    sb   $t0, 0($3)   # 4
    addiu $2,$2,1    # 5
    addiu $3,$3,1    # 6
    addiu $1,$1,-1   # 7
    bgtz $1, Lcopy   # 8
jr $ra                # 9
```

Because `$1` (the loop counter) contains **zero**, the first branch `bgtz $1, Lcopy` evaluates false. Control therefore **falls through** to the next instruction, which is the first `jr $ra`. The routine returns immediately; none of the instructions inside the loop (3‑9) are ever fetched or retired.

---

## Counting the executed instructions  

| Step | Instruction executed | Reason |
|------|----------------------|--------|
| 1    | `bgtz $1, Lcopy`     | The initial branch is always executed. |
| 2    | `jr $ra`             | Because the branch was not taken, this is the next instruction and it terminates the routine. |
| –    | Remaining instructions (3‑9) | **Never executed** – the loop body is skipped. |

Hence the total number of instructions that actually **execute** is:

\[
\boxed{2\ \text{instructions}} .
\]

(If one counts *dynamic* instructions, each of those two is fetched, decoded, and retired exactly once.)

---

### Summary  

* With `ECX = 0`, the MIPS implementation performs only the initial branch test and the return instruction.  
* Therefore the routine executes **2** instructions in total, in stark contrast to the single‑byte‑code `REP MOVSB` that also performs “zero copies” in a single x86 instruction.
