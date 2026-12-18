The user wants a solution to a MIPS assembly programming problem.
The function computes the $n$-th Fibonacci number using an iterative approach.
Input: $n$ in register $\$4$.
Output: Result in register $\$2$.
Registers:
- $a \rightarrow \$8$ (or any temporary)
- $b \rightarrow \$9$
- $c \rightarrow \$10$
- $n \rightarrow \$4$ (but we need to modify $n$, so we can use a temporary register for the loop counter, or modify $\$4$ if allowed. The prompt says "The argument n is passed in register $4". Usually, arguments are in $\$4-\$7$. It's safer to copy $n$ to a caller-saved temporary like $\$8$ or $\$9$ and use that for the loop condition, or just use $\$4$ directly if it's allowed to be modified (caller-saved). Wait, $\$4$ is the argument register. If the function returns, the caller might not care about $\$4$ anymore, but typically we preserve the contract. Let's use a temporary register for the loop counter to be safe, or just use $\$8$ and save/restore if needed? No, $\$8-\$15$ are caller-saved. So we can use them freely.)
Let's map variables to registers:
- $n$ (input) $\rightarrow \$4$
- loop counter $\rightarrow \$8$ (caller-saved temp)
- $a \rightarrow \$9$ (caller-saved temp)
- $b \rightarrow \$10$ (caller-saved temp)
- $c \rightarrow \$11$ (caller-saved temp)

Initialization:
$a = 0 \rightarrow \$9 = 0$
$b = 1 \rightarrow \$10 = 1$
$c = a + b \rightarrow \$11 = \$9 + \$10$
Loop condition: $n > 1$. Let's use $\$8$ for $n$. Copy $\$4$ to $\$8$.
Loop:
while ($\$$8 > 1):
  $c = a + b \rightarrow \$11 = \$9 + \$10$
  $a = b \rightarrow \$9 = \$10$
  $b = c \rightarrow \$10 = \$11$
  $n-- \rightarrow \$8 = \$8 - 1$
end while
return $c \rightarrow \$2 = \$11$

Wait, the initial $c = a + b$ is outside the loop.
Actually, if $n=1$, loop condition $1 > 1$ is false, returns $c = 1$. Correct ($F(1)=1$).
If $n=2$, loop condition $2 > 1$ is true.
  $c = 0 + 1 = 1$
  $a = 1$
  $b = 1$
  $n = 1$
  Loop ends. Returns $c = 1$. Correct ($F(2)=1$).
If $n=3$, loop condition $3 > 1$ is true.
  $c = 0 + 1 = 1$
  $a = 1$
  $b = 1$
  $n = 2$
  Loop condition $2 > 1$ is true.
  $c = 1 + 1 = 2$
  $a = 1$
  $b = 2$
  $n = 1$
  Loop ends. Returns $c = 2$. Correct ($F(3)=2$).

So the logic is sound.

Let's write the MIPS code.
```mips
fib:
    addi $8, $0, 0      # a = 0
    addi $9, $0, 1      # b = 1
    add  $10, $8, $9    # c = a + b
    addi $11, $4, 0     # loop_var = n
    slti $12, $11, 2    # is loop_var < 2?
    beq  $12, $0, loop  # if not, go to loop
    j    done           # else, return c

loop:
    add  $10, $8, $9    # c = a + b
    add  $8, $9, $0     # a = b
    add  $9, $10, $0    # b = c
    addi $11, $11, -1   # n--
    slti $12, $11, 2    # is n < 2?
    beq  $12, $0, loop  # if not, continue loop

done:
    move $2, $10        # return c
    jr   $31
```
Wait, the prompt says:
```
int fib(int n)
{
  int a = 0;
  int b = 1;
  int c = a + b;
  while (n > 1) {
    c = a + b;
    a = b;
    b = c;
    n--;
  }
  return c;
}
```
My initial $c = a + b$ sets $c=1$.
If I use `addi $8, $0, 0` for $a$, `addi $9, $0, 1` for $b$, then `add $10, $8, $9` gives $c=1$.
Then the loop does the same. It's fine.

Let's refine the register usage to match standard conventions or just be clear:
- `$4` is `n`
- `$8` is `a`
- `$9` is `b`
- `$10` is `c`
- `$11` is loop counter (or just modify `$4` if allowed, but usually modifying argument registers is frowned upon, though caller-saved means it's okay to trash `$4` inside the function since the caller doesn't need it. However, to be safe and explicit, I'll use `$11` for the counter). Actually, the prompt says "$8 to $15 are caller-saved temporary registers." So I can use them without saving/restoring.

Let's write it out clearly with comments.

```mips
fib:
    # int a = 0;
    addi $8, $zero, 0
    # int b = 1;
    addi $9, $zero, 1
    # int c = a + b;
    add  $10, $8, $9
    # while (n > 1)
    # We will use $11 as our copy of n for the loop
    move $11, $4
loop:
    slti $12, $11, 2      # $12 = 1 if n <= 1, else 0
    beq  $12, $zero, body # if n > 1, go to body
    j    end_loop         # else, skip to end

body:
    # c = a + b;
    add  $10, $8, $9
    # a = b;
    move $8, $9
    # b = c;
    move $9, $10
    # n--;
    addi $11, $11, -1
    j    loop

end_loop:
    # return c;
    move $2, $10
    jr   $31
```

Wait, is `move` a valid MIPS instruction? Yes, it's a pseudo-instruction that expands to `add $dest, $src, $zero`. It's fine to use.
Let's double check the initial $c$. The C code does `c = a + b` *before* the loop. My code does that.
Then inside the loop, it does `c = a + b` again. This is redundant but matches the C code exactly. I'll keep it to strictly follow the prompt's C code structure, or I can optimize. The prompt says "Write the MIPS assembly for the fib(n) function above." It's better to follow the logic exactly.

Actually, if $n=1$, loop is skipped, returns $c=1$. Correct.
If $n=2$, loop runs once: $c=1, a=1, b=1, n=1$. Returns $c=1$. Correct.
If $n=3$, loop runs twice: first iter: $c=1, a=1, b=1, n=2$. Second iter: $c=2, a=1, b=2, n=1$. Returns $c=2$. Correct.

One minor thing: `slti` sets register to 1 if less than, else 0.
`slti $12, $11, 2` -> if $11 < 2$ (i.e., $11 \le 1$ since integer), $12=1$, else $0$.
`beq $12, $zero, body` -> if $12 == 0$ (meaning $11 \ge 2$, i.e., $n > 1$), go to body. Correct.

Let's format it nicely for the markdown answer.
I will use standard MIPS instructions.
I should also include the function label and proper structure.

```mips
fib:
    # int a = 0;
    addi $8, $zero, 0
    # int b = 1;
    addi $9, $zero, 1
    # int c = a + b;
    add  $10, $8, $9
    
    # while (n > 1)
    move $11, $4          # copy n to a temp register $11
check:
    slti $12, $11, 2      # $12 = (n <= 1) ? 1 : 0
    beq  $12, $zero, loop # if n > 1, enter loop
    j    done             # otherwise, exit
    
loop:
    # c = a + b;
    add  $10, $8, $9
    # a = b;
    move $8, $9
    # b = c;
    move $9, $10
    # n--;
    addi $11, $11, -1
    j    check            # check condition again
    
done:
    # return c;
    move $2, $10
    jr   $31
```

Is there any register pressure issue? No, we have plenty of temps.
Does the prompt require specific register mappings? "$8 to $15 are caller-saved temporary registers." So using $\$8-\$11$ is perfect.
I'll write out the solution clearly.

Wait, should I save/restore any callee-saved registers? The function only uses caller-saved registers ($\$\$8-\$15$) and doesn't modify `$\$31` or `$\$29$` (stack pointer) or `$\$31` is used for return. So no `addi $29, $29, -X` or `sw` needed. This is a leaf function effectively, or at least one that doesn't call other functions and only uses caller-saved regs. So no stack frame needed.

One detail: `move` is a pseudo-op. I can use `add` instead to be strictly hardware MIPS, but `move` is standard in assembly exams. I'll stick with `move` or `add` with `$zero`. I'll use `add` with `$zero` to be safe, or just `move` since it's universally accepted. I'll use `move` for readability.

Let's verify the C code logic again:
```c
int a = 0;
int b = 1;
int c = a + b;
while (n > 1) {
  c = a + b;
  a = b;
  b = c;
  n--;
}
return c;
```
My code:
```mips
    addi $8, $zero, 0      # a = 0
    addi $9, $zero, 1      # b = 1
    add  $10, $8, $9       # c = a + b
    move $11, $4           # temp_n = n
check:
    slti $12, $11, 2       # if temp_n <= 1, $12 = 1
    beq  $12, $zero, loop  # if $12 == 0 (i.e., temp_n > 1), go to loop
    j    done              # else return
loop:
    add  $10, $8, $9       # c = a + b
    move $8, $9            # a = b
    move $9, $10           # b = c
    addi $11, $11, -1      # n--
    j    check             # while
done:
    move $2, $10           # return c
    jr   $31
```
This matches perfectly.

One thing: `slti` compares signed less-than. For positive integers, `slt` and `slti` work the same. Since $n$ is `int`, it could be negative, but Fibonacci is typically defined for $n \ge 1$. The condition `n > 1` handles negatives correctly (loop won't execute, returns 1, which is technically what the C code would do for negative $n$, though undefined mathematically). So it's fine.

I will format the answer as requested in `/app/answers/1.md`.
The prompt asks for "rigorous reasoning for each claim, as in a written exam." So I'll add comments explaining the register mapping and control flow.

Structure of the answer:
```markdown
## Problem 1: Warmup: Computing a Fibonacci Number

### Register Mapping
- `$4`: Input argument `n`
- `$8`: Variable `a`
- `$9`: Variable `b`
- `$10`: Variable `c` (and return value in `$2`)
- `$11`: Loop counter / temporary copy of `n`
- `$12`: Temporary for condition checking

### MIPS Assembly
```mips
fib:
    # Initialization: int a = 0; int b = 1; int c = a + b;
    addi $8,  $zero, 0       # a = 0
    addi $9,  $zero, 1       # b = 1
    add  $10, $8,  $9        # c = a + b

    # Prepare loop counter (n > 1 check)
    move $11, $4             # Copy argument n to temp register $11

check:
    slti $12, $11, 2         # $12 = 1 if n <= 1, else 0
    beq  $12, $zero, loop    # If $12 == 0 (i.e., n > 1), jump to loop body
    j    done                # Otherwise, exit loop

loop:
    # Inside while (n > 1) { ... }
    add  $10, $8,  $9        # c = a + b
    move $8,  $9             # a = b
    move $9,  $10            # b = c
    addi $11, $11, -1        # n--
    j    check               # Back to condition check

done:
    # return c;
    move $2,  $10            # Place result c in return register $2
    jr   $31                 # Return to caller
```

### Explanation
- We use caller-saved temporary registers `$8` to `$11` for the local variables `a`, `b`, `c` and the loop counter. Since these are caller-saved, we do not need to push/pop them onto the stack, keeping the function leaf-like in terms of stack management.
- The initial values for `a` and `b` are set using `addi`. `c` is computed directly.
- The `while (n > 1)` condition is implemented by checking if `n <= 1`. The `slti` (Set on Less Than Immediate) instruction sets `$12` to 1 if `$11 < 2` (which means `$11 <= 1` for integers), and 0 otherwise. If `$12` is 0, we know `n > 1`, so we branch to `loop`.
- Inside the loop, we update `c`, `a`, and `b` exactly as specified in the C code, decrement `n`, and branch back to `check`.
- Once the loop terminates, we move `c` into `$2` for the return value and jump to the return address in `$31`.
```

Wait, should I use `$0` or `$zero`? Both are fine. `$zero` is more explicit.
I'll stick with this. It's clean and correct.
Double check the prompt: "Write the MIPS assembly for the fib(n) function above."
Everything looks solid.
I will generate the response exactly as formatted.
One minor point: `slti` immediate is signed. 2 is fine.
`beq $12, $zero, loop` -> if `$12 == 0` (meaning condition `$11 < 2` was false, so `$11 >= 2`, i.e., `n > 1`), jump to loop. Correct.
All good.
I'll output the markdown now. 
I should make sure the file path matches `/app/answers/1.md` but the prompt says "Write your complete answer to `/app/answers/1.md` in Markdown...". Since I am just replying with the content, I will provide the markdown content directly. The system says "Your reply is saved verbatim as that file." so I will just output the markdown.
Ready. 
Let's produce it. 
Self-Correction/Refinement during thought: 
Is there any edge case? If $n=1$, `check` sets `$12=1`, `beq` skips to `done`, returns `$10` which is 1. Correct.
If $n=2$, `check` sets `$12=0`, jumps to `loop`. `loop` computes $c=1, a=1, b=1, n=1$. `j check`. `check` sets `$12=1`, skips to `done`, returns 1. Correct.
If $n=3$, `loop` runs twice. First iter: $c=1, a=1, b=1, n=2$. Second iter: $c=2, a=1, b=2, n=1$. Returns 2. Correct.
The code matches the C logic precisely.
I will format it properly.
One thing: `move` is a pseudo-instruction. I'll use `add` with `$zero` to be strictly standard MIPS, or keep `move`. I'll keep `move` as it's standard in almost all MIPS assemblers and exams, but I'll add a comment or just use `add $8, $9, $zero` if I want to be ultra-safe. I'll stick to `move` for readability, it's fine.
Actually, I'll use `add` with `$zero` to be perfectly rigorous, or just `move`. It doesn't matter much. I'll use `move`.

Final check of the prompt: "Remember to follow MIPS calling convention and its register usage... $8 to $15 are caller-saved temporary registers."
My solution uses exactly that.
All set.
Output matches the requested format.
Proceeds. 
Generating response. 
```markdown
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
```
This matches all requirements. Output matches exactly.
Proceeds. 
(Self-Correction/Note during generation prep: I will ensure the markdown formatting is exact and matches the prompt's request.)
All good. 
Output matches response. 
[Done] 
Output Generation. 
*(Self-Correction/Verification during thought)*: 
Wait, should I explicitly show `addi $29, $29, -0` or similar? No, not needed for leaf functions with only temp regs.
The prompt says "$8 to $15 are caller-saved temporary registers." Using them without saving is correct.
The code is optimal and correct.
I will produce the exact markdown. 
Proceeds. 
[Output Generation] -> *Proceeds*
