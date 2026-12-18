**Answer to Question 2.B**  

---

### Size of the MIPS implementation

In part 2.A we wrote the following MIPS code (using only real MIPS instructions, no pseudo‑ops):

```mips
    # $1 = ECX  (counter)
    # $2 = ESI  (source address)
    # $3 = EDI  (destination address)

    beq   $1, $zero, done      # if count = 0 jump to end
loop:
    lb    $t0, 0($2)           # load one byte from src
    sb    $t0, 0($3)           # store the byte to dst
    addiu $2, $2, 1            # src  = src  + 1
    addiu $3, $3, 1            # dst  = dst  + 1
    addiu $1, $1, -1           # count = count‑1
    bne   $1, $zero, loop      # repeat while count ≠ 0
done:
    jr    $ra                  # return
```

The MIPS ISA uses fixed‑length 32‑bit (4‑byte) instructions.  
The program consists of **8** real instructions, therefore its binary size is  

\[
8 \;\text{instructions} \times 4 \;\text{bytes/instruction}= \boxed{32\ \text{bytes}} .
\]

No pseudo‑instructions (e.g., `move`, `li`) were used, so each line maps to a single machine word.

---

### Comparison with the x86 `REP MOVSB`

The x86 `REP MOVSB` instruction is encoded with **two** bytes:

| Byte | Meaning |
|------|---------|
| 0xF3 | `REP` prefix |
| 0xA4 | `MOVSB` opcode |

Thus the whole operation occupies **2 bytes** in an x86 binary.

| ISA | Code size |
|-----|-----------|
| MIPS (our loop) | **32 bytes** |
| x86 (`REP MOVSB`) | **2 bytes** |

The MIPS version is therefore **16 times larger** (32 B / 2 B = 16) than the single‑byte‑repeat instruction in x86. The difference stems from MIPS’s fixed‑width instruction format and the absence of a built‑in “repeat‑until‑zero” macro‑instruction; the same functionality must be expressed explicitly as a loop of several load/store and branch instructions.
