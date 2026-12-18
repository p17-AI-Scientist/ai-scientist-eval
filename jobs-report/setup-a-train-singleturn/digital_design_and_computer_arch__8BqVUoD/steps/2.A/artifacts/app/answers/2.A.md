```mips
rep_movsb:
    beqz $1, end_rep_movsb  # if ECX (count) is zero, end loop

loop_rep_movsb:
    lb $8, 0($2)            # load byte from source address (ESI) into $8
    sb $8, 0($3)            # store byte from $8 into destination address (EDI)
    addi $2, $2, 1          # increment source address (ESI) by 1
    addi $3, $3, 1          # increment destination address (EDI) by 1
    addi $1, $1, -1         # decrement count (ECX) by 1
    bnez $1, loop_rep_movsb # if ECX (count) is not zero, repeat loop

end_rep_movsb:
    jr $31                 # return to caller
```

### Explanation:
1. **Initial Check**: The instruction `beqz $1, end_rep_movsb` checks if the count (ECX) is zero. If it is, the function ends immediately.
2. **Loop Body**:
   - `lb $8, 0($2)` loads a byte from the source address (ESI) into a temporary register `$8`.
   - `sb $8, 0($3)` stores the byte from `$8` into the destination address (EDI).
   - `addi $2, $2, 1` and `addi $3, $3, 1` increment the source and destination addresses by 1, respectively.
   - `addi $1, $1, -1` decrements the count (ECX) by 1.
3. **Loop Condition**: The instruction `bnez $1, loop_rep_movsb` checks if the count (ECX) is not zero. If it is not zero, the loop continues.
4. **End of Function**: The instruction `jr $31` returns to the caller.

This MIPS assembly code effectively replicates the functionality of the x86 REP MOVSB instruction by copying ECX bytes from the source address (ESI) to the destination address (EDI).
