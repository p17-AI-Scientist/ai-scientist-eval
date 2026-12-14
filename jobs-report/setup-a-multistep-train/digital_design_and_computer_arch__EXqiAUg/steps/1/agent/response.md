

```markdown
### Register Allocation Strategy
To implement the `fib(n)` function efficiently while adhering to the MIPS calling convention:
- **`$a0` (`$4`)**: Holds the input argument `n`.
- **`$t0` (`$8`)**: Holds variable `a`.
- **`$t1` (`$9`)**: Holds variable `b`.
- **`$t2` (`$10`)**: Holds variable `c`.
- **`$t3` (`$11`)**: Temporary register for evaluating the loop condition.
- **`$v0` (`$2`)**: Holds the return value `c`.

Since `fib` is a leaf function (it does not invoke other functions), it does not need to preserve `$ra` (`$31`) or `$sp` (`$29`) on the stack. We can safely use caller-saved registers (`$8`–`$15`) without stack manipulation, satisfying the specified ABI constraints.

### MIPS Assembly Code
```mips
fib:
    # Initialization phase: int a = 0; int b = 1; int c = a + b;
    li   $t0, 0          # a = 0
    li   $t1, 1          # b = 1
    li   $t2, 1          # c = a + b = 0 + 1 = 1

loop_cond:
    # while (n > 1)
    slti $t3, $a0, 2     # $t3 = 1 if n < 2 (i.e., n <= 1), else 0
    beq  $t3, $zero, loop_body  # If n > 1, execute loop body
    j    end_loop        # Otherwise, exit loop

loop_body:
    add  $t2, $t0, $t1   # c = a + b
    move $t0, $t1        # a = b
    move $t1, $t2        # b = c
    addi $a0, $a0, -1    # n--

    j    loop_cond       # Re-evaluate loop condition

end_loop:
    move $v0, $t2        # Place result c in return register $2
    jr   $ra             # Return to caller
```

### Rigorous Reasoning & Step-by-Step Translation

**1. Register Selection & Calling Convention Compliance**
The MIPS ABI mandates that the first argument resides in `$a0` (`$4`) and the return value in `$v0` (`$2`). The C variables `a`, `b`, and `c` are mapped to `$t0`, `$t1`, and `$t2` respectively. These fall within the `$8`–`$15` caller-saved range. Because `fib` is a leaf procedure with no nested calls, the compiler/assembler does not need to save or restore these registers on the stack, minimizing instruction count and preserving execution speed. `$t3` is used as a scratch register for branching logic, which is standard practice.

**2. Initialization Phase**
The C statement `int c = a + b;` computes `0 + 1 = 1`. This is directly translated into three `li` (load immediate) pseudoinstructions, which expand to `addi $reg, $zero, imm` under the hood. Using immediate loads here is optimal as the values are constants known at compile time.

**3. Loop Condition Translation**
MIPS lacks a direct `bgt` (branch if greater than) instruction for integers. The condition `while (n > 1)` is inverted to `n <= 1` for efficient testing using `slti` (set on less than immediate). 
- `slti $t3, $a0, 2` sets `$t3` to `1` if `$a0 < 2`, and `0` otherwise.
- `beq $t3, $zero, loop_body` branches to the body only when `$t3 == 0` (i.e., when `n > 1`). 
- If `$t3 == 1`, execution falls through to `j end_loop`, correctly terminating the loop when `n <= 1`.

**4. Loop Body Translation**
The C statements are translated sequentially, preserving data dependencies:
- `c = a + b` → `add $t2, $t0, $t1`. This computes the sum and stores it in the `c` register.
- `a = b` → `move $t0, $t1`. Copies the old value of `b` into `a`. The `move` pseudoinstruction is equivalent to `add $t0, $t1, $zero`.
- `b = c` → `move $t1, $t2`. Copies the *newly computed* `c` into `b`. The ordering is critical here; updating `a` first does not affect `b`'s assignment because `c` is already in `$t2`.
- `n--` → `addi $a0, $a0, -1`. Modifies the argument register in-place, avoiding extra moves.
The unconditional jump `j loop_cond` creates the loop structure, feeding back to the condition check.

**5. Return Phase & Correctness Verification**
Per the ABI, the function must place its result in `$v0` (`$2`) before returning. `move $v0, $t2` copies the final Fibonacci number into the return register. `jr $ra` (`$31`) transfers control back to the instruction following the `jal fib` call.

*Correctness Trace:*
- `n = 1`: `slti` sets `$t3 = 1`. `beq` does not branch. Jumps to `end_loop`. Returns `c = 1`. (Matches $F(1)=1$)
- `n = 2`: Enters `loop_body` once. `c=1, a=1, b=1, n=1`. Next iteration exits loop. Returns `c = 1`. (Matches $F(2)=1$)
- `n = 3`: Executes body twice. After 1st iter: `c=1, a=1, b=1, n=2`. After 2nd iter: `c=2, a=1, b=2, n=1`. Exits. Returns `2`. (Matches $F(3)=2$)
The iterative translation exactly mirrors the provided C logic, runs in $O(n)$ time, uses $O(1)$ registers, and strictly adheres to the MIPS calling convention.
```