

## Problem 1: Warmup: Computing a Fibonacci Number

### Register Allocation & Mapping
To implement the iterative Fibonacci function while adhering to the MIPS calling convention, we map the C variables and control flow to caller-saved temporary registers (`$8`–`$15`), which do not require stack saving/restoring within this leaf function:
- `$4`: Input argument `n`
- `$8`: Local variable `a`
- `$9`: Local variable `b`
- `$10`: Local variable `c` (will also hold the return value)
- `$11`: Temporary copy of `n` for loop condition checking
- `$12`: Temporary register for branch condition evaluation

### MIPS Assembly Code
```mips
fib:
    # int a = 0;
    addi $8, $zero, 0       
    # int b = 1;
    addi $9, $zero, 1       
    # int c = a + b;
    add  $10, $8, $9        

    # while (n > 1) { ... }
    move $11, $4            # Copy argument n to temp register $11

check:
    slti $12, $11, 2        # $12 = 1 if n <= 1, else $12 = 0
    beq  $12, $zero, loop   # If $12 == 0 (meaning n > 1), enter loop body
    j    done               # Otherwise, exit loop

loop:
    # c = a + b;
    add  $10, $8, $9        
    # a = b;
    move $8, $9             
    # b = c;
    move $9, $10            
    # n--;
    addi $11, $11, -1       
    j    check              # Re-evaluate while condition

done:
    # return c;
    move $2, $10            
    jr   $31                # Return to caller using saved return address
```

### Rigorous Reasoning & Explanation
1. **Initialization**: The C code initializes `a = 0`, `b = 1`, and `c = a + b`. We directly translate this using `addi` to load constants into `$8` and `$9`, and `add` to compute `c` into `$10`. Since `c` is initialized to `1` before any loop iteration, this correctly establishes the base state for the sequence.
2. **Loop Condition Handling**: The `while (n > 1)` condition is inverted for branch efficiency. We use `slti $12, $11, 2`, which sets `$12` to `1` if `$11 < 2` (equivalent to `$11 \le 1` for integers) and `0` otherwise. The `beq $12, $zero, loop` instruction branches to the loop body only when `$12` is `0`, meaning the original condition `n > 1` holds true. This matches the exact control flow of the `while` loop.
3. **Loop Body Execution**: Inside the loop, we strictly follow the assignment order given in the C code:
   - `c = a + b` updates `$10`.
   - `a = b` shifts the older `b` into `a`.
   - `b = c` updates `b` with the newly computed Fibonacci number.
   - `n--` decrements the loop counter in `$11`.
   This sequence correctly propagates the Fibonacci state for each iteration.
4. **Return Value & Convention Compliance**: The function exclusively uses caller-saved registers (`$8`–`$11`) for local state, meaning no `sw`/`lw` or stack pointer adjustments are necessary. Upon loop termination, the final value of `c` (in `$10`) is moved to `$2`, the designated return register in the MIPS ABI, and execution returns to the address stored in `$31`. This strictly adheres to the MIPS calling convention outlined in the problem statement.