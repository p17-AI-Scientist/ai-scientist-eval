```mips
rep_movsb:
    # Prologue
    addi $sp, $sp, -4       # Allocate space on the stack for 1 word
    sw $1, 0($sp)           # Save $1 (callee-saved register)

    # Initialize loop counter
    move $8, $1             # $8 = count = ECX

    # Check if count is zero
    beq $8, $0, rep_movsb_end  # If count == 0, branch to rep_movsb_end

rep_movsb_loop:
    # Load byte from source address
    lb $4, 0($2)            # $4 = *ESI

    # Store byte to destination address
    sb $4, 0($3)            # *EDI = $4

    # Increment source and destination pointers
    addi $2, $2, 1          # ESI++
    addi $3, $3, 1          # EDI++

    # Decrement loop counter
    addi $8, $8, -1         # count--

    # Check if count is zero
    bne $8, $0, rep_movsb_loop  # If count != 0, branch to rep_movsb_loop

rep_movsb_end:
    # Epilogue
    lw $1, 0($sp)           # Restore $1
    addi $sp, $sp, 4        # Deallocate stack space
    jr $31                  # Return to caller
```
