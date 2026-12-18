The size of the MIPS assembly code I wrote in part (a) is 20 bytes. Here's the breakdown:

1. `li $4, 0` - 4 bytes
2. `add $5, $1, $2` - 4 bytes
3. `add $6, $1, $3` - 4 bytes
4. `bnez $1, loop` - 4 bytes
5. `j end` - 4 bytes

The loop itself would be:

1. `lb $7, 0($2)` - 4 bytes
2. `sb $7, 0($3)` - 4 bytes
3. `addi $2, $2, 1` - 4 bytes
4. `addi $3, $3, 1` - 4 bytes
5. `addi $1, $1, -1` - 4 bytes
6. `bnez $1, loop` - 4 bytes

Total: 20 bytes (excluding the label and end directive)

In comparison, the x86 REP MOVSB instruction occupies only 2 bytes. This demonstrates the compactness of complex instructions in x86 compared to the more straightforward, but verbose, MIPS ISA. The MIPS code is about 10 times larger than the x86 instruction for this specific operation. This is a typical trade-off in complex ISAs, where complex instructions can encode operations that would take many simple instructions in a RISC architecture like MIPS.
