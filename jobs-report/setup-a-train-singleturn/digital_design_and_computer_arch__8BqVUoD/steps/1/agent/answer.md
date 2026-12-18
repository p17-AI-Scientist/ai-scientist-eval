```mips
fib:
    # Prologue
    addi $sp, $sp, -12      # Allocate space on the stack for 3 words
    sw $16, 8($sp)          # Save $s0 (callee-saved)
    sw $17, 4($sp)          # Save $s1 (callee-saved)
    sw $18, 0($sp)          # Save $s2 (callee-saved)

    # Initialize variables
    move $16, $zero         # $s0 = a = 0
    li $17, 1              # $s1 = b = 1
    move $18, $16           # $s2 = c = a + b = 0 + 1 = 1

    # While loop condition (n > 1)
    ble $4, 1, fib_end      # if n <= 1, end loop

fib_loop:
    # c = a + b
    add $18, $16, $17       # $s2 = $s0 + $s1

    # a = b
    move $16, $17           # $s0 = $s1

    # b = c
    move $17, $18           # $s1 = $s2

    # n--
    addi $4, $4, -1         # $a0 = $a0 - 1

    # While loop condition (n > 1)
    bgt $4, 1, fib_loop     # if n > 1, continue loop

fib_end:
    # Return c
    move $2, $18            # $v0 = $s2

    # Epilogue
    lw $18, 0($sp)          # Restore $s2
    lw $17, 4($sp)          # Restore $s1
    lw $16, 8($sp)          # Restore $s0
    addi $sp, $sp, 12       # Deallocate stack space
    jr $31                  # Return to caller
```
