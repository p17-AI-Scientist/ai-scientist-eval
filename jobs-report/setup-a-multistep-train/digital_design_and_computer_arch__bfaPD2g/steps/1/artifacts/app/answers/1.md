```mips
fib:
    # Prologue
    addi $sp, $sp, -12      # Allocate space on the stack for 3 words
    sw $16, 8($sp)          # Save $16 (callee-saved register)
    sw $17, 4($sp)          # Save $17 (callee-saved register)
    sw $18, 0($sp)          # Save $18 (callee-saved register)

    # Initialize variables
    move $16, $0            # $16 = a = 0
    li $17, 1               # $17 = b = 1
    move $18, $4            # $18 = n

    # Check if n > 1
    ble $18, 1, fib_end     # If n <= 1, branch to fib_end

fib_loop:
    # Compute c = a + b
    add $8, $16, $17        # $8 = c = a + b

    # Update a = b
    move $16, $17           # $16 = a = b

    # Update b = c
    move $17, $8            # $17 = b = c

    # Decrement n
    addi $18, $18, -1       # n--

    # Check if n > 1
    bgt $18, 1, fib_loop    # If n > 1, branch to fib_loop

fib_end:
    # Return c
    move $2, $17            # $2 = c (return value)

    # Epilogue
    lw $18, 0($sp)          # Restore $18
    lw $17, 4($sp)          # Restore $17
    lw $16, 8($sp)          # Restore $16
    addi $sp, $sp, 12       # Deallocate stack space
    jr $31                  # Return to caller
```
