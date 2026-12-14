**/app/answers/2.A.md**

---

## Mapping of x86 to MIPS registers  

| x86 register | Role in `REP MOVSB` | Chosen MIPS register |
|--------------|--------------------|----------------------|
| `ECX` (count) | Loop counter – number of bytes to copy | **`$1`** (as stipulated) |
| `ESI` (source address) | Source pointer | **`$2`** |
| `EDI` (dest address)   | Destination pointer | **`$3`** |
| temporary byte value   | Holds the byte read from memory | **`$t0`** (`$8`) – a caller‑saved temporary, free to use inside the routine |

The three x86 registers are already bound to `$1`, `$2`, `$3` by the problem statement, so we keep those bindings unchanged.  

---

## Minimal‑size MIPS implementation of `REP MOVSB`

```mips
        .text
        .globl  rep_movsb
rep_movsb:
        bgtz    $1, Lcopy          # if ECX > 0 jump to the copy loop,
        jr      $ra                # otherwise just return

Lcopy:  lb      $t0, 0($2)         # load 1 byte from [ESI] into $t0
        sb      $t0, 0($3)         # store that byte to [EDI]
        addiu   $2, $2, 1          # ++ESI
        addiu   $3, $3, 1          # ++EDI
        addiu   $1, $1, -1         # --ECX
        bgtz    $1, Lcopy          # repeat while ECX > 0
        jr      $ra                # return to caller
```

### Explanation of each instruction  

| Instruction | Effect (x86‑style description) |
|-------------|---------------------------------|
| `bgtz $1, Lcopy` | If the counter `ECX` is zero, skip the loop and return; otherwise start copying. |
| `lb $t0,0($2)`   | `AL = *ESI` – read one byte from the source address. |
| `sb $t0,0($3)`   | `*EDI = AL` – write the byte to the destination address. |
| `addiu $2,$2,1`  | `ESI++` – advance source pointer. |
| `addiu $3,$3,1`  | `EDI++` – advance destination pointer. |
| `addiu $1,$1,-1` | `ECX--` – one fewer byte left to copy. |
| `bgtz $1, Lcopy` | Loop back while more bytes remain. |
| `jr $ra`         | Return control to the caller (the equivalent of finishing the single‑instruction `REP MOVSB`). |

### Why this is size‑optimal  

* Only **one** temporary register (`$t0`) is required; all three required x86 registers are already supplied.  
* The loop condition is tested **once per iteration** using `bgtz`, which combines the “>0?” test and the branch into a single instruction.  
* The entry‑side test (`bgtz $1, Lcopy`) allows us to avoid an extra `nop` or `move $zero,$zero` that a separate `beqz`/`j` sequence would need.  
* No stack frame is needed because the routine does not call any other function and uses only caller‑saved temporaries.  

Thus the code uses the smallest possible number of instructions while faithfully reproducing the semantics of the Intel `REP MOVSB` instruction.
