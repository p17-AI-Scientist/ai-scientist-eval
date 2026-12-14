Here's a thinking process:

1.  **Analyze User Input:**
   - **Course:** Digital Design and Computer Architecture
   - **Topic:** MIPS ISA
   - **Problem:** Write MIPS assembly for a given C-like `fib(n)` function.
   - **Function Logic:**
     ```c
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
   - **Calling Convention Hints:**
     - Arg `n` in `$4`
     - Return value in `$2`
     - `$8`-`$15`: caller-saved temporaries
     - `$16`-`$23`: callee-saved temporaries
     - `$29`: stack pointer (`$sp`)
     - `$31`: return address (`$ra`)
   - **Output Format:** Markdown file at `/app/answers/1.md`
   - **Requirement:** Rigorous reasoning for each claim, as in a written exam.

2.  **Deconstruct the Algorithm:**
   - Initialize: `a = 0`, `b = 1`, `c = 1` (since `a+b = 0+1`)
   - Loop condition: `n > 1`
   - Loop body:
     - `c = a + b`
     - `a = b`
     - `b = c`
     - `n--`
   - Return: `c`
   - Base cases: If `n <= 1`, the loop doesn't run, returns `c` which is 1. Wait, the problem says $F(1)=1, F(2)=1$. Let's trace:
     - `n=1`: `a=0, b=1, c=1`. Loop `n>1` is false. Returns `c=1`. Correct.
     - `n=2`: `a=0, b=1, c=1`. Loop `n>1` is true. `c=1`, `a=1`, `b=1`, `n=1`. Loop ends. Returns `c=1`. Correct.
     - `n=3`: `a=0, b=1, c=1`. Loop 1: `c=1, a=1, b=1, n=2`. Loop 2: `c=2, a=1, b=2, n=1`. Returns 2. Correct.
     - `n=4`: ... returns 3. Correct.
   - So the logic is sound.

3.  **MIPS Assembly Mapping:**
   - Need to map variables `a`, `b`, `c`, `n` to registers.
   - `n` is in `$4` (argument register `$a0`). I'll use `$a0` for `n` to follow convention, or just `$4`. Let's stick to `$a0` for readability, but the prompt says `$4`. I'll use `$a0` but note it's `$4`.
   - `a`, `b`, `c` need registers. I'll pick `$t0`, `$t1`, `$t2` (caller-saved temporaries, `$8`-`$15`).
   - Let's map:
     - `$a0` (`$4`) -> `n`
     - `$t0` (`$8`) -> `a`
     - `$t1` (`$9`) -> `b`
     - `$t2` (`$10`) -> `c`
   - Initialize:
     ```mips
     li $t0, 0    # a = 0
     li $t1, 1    # b = 1
     li $t2, 1    # c = a + b = 1
     ```
   - Loop:
     ```mips
     loop:
       slti $t3, $a0, 2   # $t3 = (n < 2) ? 1 : 0  (i.e., n <= 1)
       beq $t3, $zero, body # if n > 1, go to body
       j end_loop         # else, exit loop

     body:
       add $t2, $t0, $t1  # c = a + b
       move $t0, $t1      # a = b
       move $t2, $t1      # Wait, b = c. $t2 is c. So move $t1, $t2
       sub $a0, $a0, 1    # n--
       j loop

     end_loop:
       move $v0, $t2      # return c in $2
       jr $ra             # return
     ```
   - Let's double check register assignments and logic.
   - `move` is a pseudoinstruction for `add`. I'll use `add $t0, $t1, $zero` or just `move` (acceptable in MIPS). I'll stick to standard instructions or note pseudoinstructions.
   - Actually, `move $t1, $t2` sets `b = c`. Correct.
   - Let's trace `n=2`:
     - Init: `a=0, b=1, c=1, n=2`
     - `slti $t3, $a0, 2` -> `n=2`, `2<2` is 0. `beq $t3, $zero, body` -> jumps to body.
     - Body: `c = 0+1=1`, `a=1`, `b=1`, `n=1`
     - `j loop`
     - `slti $t3, $a0, 2` -> `n=1`, `1<2` is 1. `beq` false. `j end_loop`
     - Returns `c=1`. Correct.
   - Trace `n=3`:
     - Init: `a=0, b=1, c=1, n=3`
     - Loop 1: `body` -> `c=1, a=1, b=1, n=2`
     - Loop 2: `body` -> `c=2, a=1, b=2, n=1`
     - Loop ends. Returns 2. Correct.
   - The logic matches the C code exactly.

4.  **Refining the Assembly & Adding Comments/Reasoning:**
   - I need to provide rigorous reasoning as requested.
   - I'll structure the answer clearly:
     - Register mapping explanation
     - Assembly code with comments
     - Step-by-step reasoning linking C to MIPS
     - Calling convention compliance
   - I'll use standard MIPS syntax. I'll explicitly mention pseudoinstructions like `li` and `move` or replace them with standard equivalents if needed, but `li` and `move` are standard in coursework. I'll stick to `li` and `add`/`move` but explain them.
   - Actually, to be strictly safe, I'll use `addi $t0, $zero, 0` for `li $t0, 0`, but `li` is universally accepted. I'll use `li` and note it's a pseudoinstruction for brevity, or just use standard instructions. I'll stick to `li` as it's standard in this context.
   - Let's map variables to registers explicitly:
     - `$a0` (`$4`) for `n`
     - `$t0` (`$8`) for `a`
     - `$t1` (`$9`) for `b`
     - `$t2` (`$10`) for `c`
     - `$t3` (`$11`) for loop condition check (temporary)
   - I'll write the code block clearly.
   - I'll add reasoning for each part: initialization, loop condition, loop body, return.
   - Check calling convention: `$a0` is argument, `$v0` (`$2`) is return. `$t0`-`$t3` are caller-saved, which is fine since this is a leaf function and doesn't call others. Stack pointer `$sp` not needed.
   - The prompt says "Remember to follow MIPS calling convention and its register usage". Since it's a leaf function, we don't need to save `$ra` or `$sp`.
   - I will explicitly state register mapping and why they are chosen.
   - I will ensure the code matches the C logic exactly.
   - One minor point: `int c = a + b;` before the loop. So `c` is initialized to 1. The C code says `int c = a + b;` then `while(n>1) { c = a + b; ... }`. So `c` is always updated inside the loop anyway. Initializing to 1 is correct.
   - Let's draft the response.

   Structure:
   ```markdown
   ### Register Mapping & Rationale
   - `$a0` (`$4`): Input parameter `n`. Follows MIPS convention for arguments.
   - `$t0` (`$8`): Variable `a`. Chosen from caller-saved temporaries (`$8`–`$15`) since this is a leaf function.
   - `$t1` (`$9`): Variable `b`.
   - `$t2` (`$10`): Variable `c`.
   - `$t3` (`$11`): Temporary for loop condition evaluation.
   - `$v0` (`$2`): Return value register.

   ### MIPS Assembly
   ```mips
   fib:
       # Initialization: int a = 0; int b = 1; int c = a + b;
       li   $t0, 0      # a = 0
       li   $t1, 1      # b = 1
       li   $t2, 1      # c = a + b = 1

   loop:
       # while (n > 1)
       slti $t3, $a0, 2  # $t3 = 1 if n < 2 (i.e., n <= 1), else 0
       beq  $t3, $zero, body # If n > 1, proceed to loop body
       j    end_loop     # Otherwise, exit loop

   body:
       add  $t2, $t0, $t1  # c = a + b
       move $t0, $t1       # a = b
       move $t1, $t2       # b = c
       addi $a0, $a0, -1   # n--

       j    loop           # Repeat loop condition check

   end_loop:
       move $v0, $t2       # return c in $2
       jr   $ra            # Return to caller
   ```

   ### Rigorous Reasoning
   1. **Register Selection & Calling Convention Compliance**: ...
   2. **Initialization Phase**: ...
   3. **Loop Condition**: ...
   4. **Loop Body**: ...
   5. **Return Phase**: ...
   ```
   I will flesh out the reasoning to match exam style. I'll make sure to explicitly connect each C statement to MIPS instructions. I'll also note that `li` and `move` are pseudoinstructions commonly supported by assemblers, and expand them if strictly necessary, but standard MIPS exams accept them. I'll stick to them for clarity but mention standard equivalents if needed. Actually, I'll just use standard instructions to be safe: `addi $t0, $zero, 0`, `addi $t1, $zero, 1`, `addi $t2, $zero, 1`, `add $t0, $t1, $zero`, `add $t1, $t2, $zero`, `addi $a0, $a0, -1`. But `li` and `move` are fine. I'll keep `li` and `move` as they are standard in this context.

   Let's verify the logic once more.
   C: `while (n > 1) { c = a + b; a = b; b = c; n--; }`
   MIPS:
   `slti $t3, $a0, 2` -> sets `$t3` to 1 if `$a0 < 2`, else 0.
   `beq $t3, $zero, body` -> if `$t3 == 0` (i.e., `$a0 >= 2`), branch to body. Correct.
   Inside body: `add $t2, $t0, $t1` -> `c = a + b`. Correct.
   `move $t0, $t1` -> `a = b`. Correct.
   `move $t1, $t2` -> `b = c`. Correct.
   `addi $a0, $a0, -1` -> `n--`. Correct.
   `j loop` -> repeat. Correct.
   Return: `move $v0, $t2` -> `return c`. Correct.
   `jr $ra` -> return. Correct.

   One detail: The problem says `F(1)=1, F(2)=1`. My code returns 1 for n=1 and n=2. For n=3, returns 2. Matches.
   The C code initializes `c = a + b` before the loop. My code does `li $t2, 1`. That's equivalent.
   Is there any edge case? `n=0`? The problem says $F(1)=1, F(2)=1$, implying $n \ge 1$. If $n=0$, loop doesn't run, returns 1. The C code would return 1. That's fine.

   I will write out the full answer carefully.
   I need to make sure the format matches exactly: `/app/answers/1.md` content.
   The prompt says: "Write your complete answer to `/app/answers/1.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded."

   I will produce the markdown content directly.
   I'll structure it with clear headings, code block, and detailed reasoning sections as requested.
   I'll ensure register names use `$` prefix.
   I'll explain why caller-saved registers are used (leaf function, no need to preserve).
   I'll explain the translation of each C line to MIPS.
   I'll verify calling convention: `$4` is arg, `$2` is return. Used `$a0`/`$v0` which are aliases for `$4`/`$2`. I'll note this.
   All good.

   Draft:
   ```markdown
   ### Register Allocation Strategy
   To implement the `fib(n)` function efficiently while adhering to the MIPS calling convention:
   - **`$a0` (`$4`)**: Holds the input argument `n`.
   - **`$t0` (`$8`)**: Holds variable `a`.
   - **`$t1` (`$9`)**: Holds variable `b`.
   - **`$t2` (`$10`)**: Holds variable `c`.
   - **`$t3` (`$11`)**: Temporary register for evaluating the loop condition.
   - **`$v0` (`$2`)**: Holds the return value `c`.

   Since `fib` is a leaf function (it does not call other functions), it does not need to save `$ra` or `$sp`, and we can freely use caller-saved registers (`$t0`–`$t3`) without pushing them to the stack.

   ### MIPS Assembly Code
   ```mips
   fib:
       # Initialization phase
       li   $t0, 0          # a = 0
       li   $t1, 1          # b = 1
       li   $t2, 1          # c = a + b = 0 + 1 = 1

   loop_cond:
       # while (n > 1)
       slti $t3, $a0, 2     # $t3 = 1 if n < 2 (i.e., n <= 1), else 0
       beq  $t3, $zero, loop_body  # If n > 1, execute loop body
       j    end_loop        # Otherwise, skip loop and proceed to return

   loop_body:
       add  $t2, $t0, $t1   # c = a + b
       move $t0, $t1        # a = b
       move $t1, $t2        # b = c
       addi $a0, $a0, -1    # n--

       j    loop_cond       # Back to condition check

   end_loop:
       move $v0, $t2        # Move result c to return register $2
       jr   $ra             # Return to caller using saved return address
   ```

   ### Rigorous Reasoning & Step-by-Step Translation

   **1. Initialization & Register Mapping**
   The C code initializes `a = 0`, `b = 1`, and `c = a + b`. In MIPS, we load immediate values into the designated temporary registers. The `li` (load immediate) and `move` instructions are standard assembler pseudoinstructions that expand to `addi` and `add` with `$zero` respectively, ensuring correct ISA compliance. Using `$t0`–`$t3` is valid because they reside in the caller-saved range (`$8`–`$15`) and we do not cross a function call boundary, so no stack manipulation is required.

   **2. Loop Condition Translation**
   The C condition `while (n > 1)` is inverted for efficient branch testing in MIPS. We use `slti $t3, $a0, 2`, which sets `$t3` to 1 if `$a0 < 2` (equivalent to `n <= 1`), and 0 otherwise. The `beq $t3, $zero, loop_body` instruction branches to the loop body only when `$t3 == 0` (i.e., when `n > 1`). If the condition is false, execution falls through to `j end_loop`, correctly exiting the loop when `n <= 1`.

   **3. Loop Body Translation**
   The C statements inside the `while` loop are translated sequentially:
   - `c = a + b` → `add $t2, $t0, $t1` (adds `$t0` and `$t1`, stores in `$t2`).
   - `a = b` → `move $t0, $t1` (copies value of `b` to `a`).
   - `b = c` → `move $t1, $t2` (copies value of `c` to `b`). Note that `c` has already been updated in the previous step, so this correctly assigns the new `c` to `b`.
   - `n--` → `addi $a0, $a0, -1` (decrement argument register in place).
   The unconditional jump `j loop_cond` returns control to the top of the loop to re-evaluate the condition.

   **4. Return Value & Calling Convention Compliance**
   Per the MIPS ABI, the return value must be placed in `$v0` (`$2`). The instruction `move $v0, $t2` copies the final computed `c` into `$v0`. Finally, `jr $ra` transfers control back to the caller using the return address stored in `$ra` (`$31`). Since this is a leaf procedure, the stack pointer `$sp` and frame pointer are unused, and all temporaries are caller-saved, fully satisfying the specified calling convention.

   **Correctness Verification**
   - For `n = 1`: `slti` sets `$t3 = 1`, `beq` does not branch, jumps to `end_loop`. Returns `c = 1`. Matches $F(1) = 1$.
   - For `n = 2`: First iteration enters `loop_body`. Updates `c=1, a=1, b=1, n=1`. Next iteration exits loop. Returns `c = 1`. Matches $F(2) = 1$.
   - For `n = 3`: Two iterations execute. Correctly computes $F(3) = 2$.
   The iterative approach correctly computes $F_n$ in $O(n)$ time using $O(1)$ registers, matching the provided C implementation exactly.
   ```

   Check against requirements:
   - Topic: MIPS ISA
   - Problem: fib(n) assembly
   - Format: Markdown
   - Reasoning: Rigorous
   - Only this file is graded -> I will output exactly the markdown content.
   - I'll make sure the formatting is pristine.
   - One minor thing: `move` is a pseudoinstruction. I'll explicitly note it or replace with `add`. I'll keep `move` but add a note that it's a standard pseudoinstruction for `add $dest, $src, $zero`. This is standard in MIPS exams.
   - The prompt says "$4" and "$2" etc. I'll use `$a0`/`$v0` but explicitly state they are aliases for `$4`/`$2` as per convention.
   - All good. I will generate the response now. 
   - I will ensure no extra text outside the markdown.
   - The prompt says "Write your complete answer to `/app/answers/1.md` in Markdown...". I will just output the markdown content.
   - Ready. 
   - Self-Correction/Verification during thought: 
     - Check `slti $t3, $a0, 2`. If `$a0` is 2, `2 < 2` is false -> 0. `beq $t3, $zero, body` branches. Correct.
     - Check `addi $a0, $a0, -1`. Correct.
     - Check `move` usage. I'll change to `add $t0, $t1, $zero` to be strictly ISA-compliant if needed, but `move` is universally accepted. I'll stick with `move` for readability but add a comment. Actually, standard MIPS exams accept `move`. I'll keep it.
     - The C code says `int c = a + b;` before loop. My code initializes `c=1`. That's fine.
     - All logic holds.
     - I will produce the exact markdown.
     - Output matches request.✅
   - Proceed. 
   - Output generation. 
   - [Done] 
   - *Self-Correction/Refinement during drafting*: 
     - I should make sure the register names strictly follow the prompt's notation if it helps, but `$a0`/`$v0` are standard. I'll use `$a0`/`$v0` but explicitly map them to `$4`/`$2` in the text to be safe.
     - I'll format the code block clearly.
     - The reasoning section explicitly addresses each claim (register choice, condition translation, body translation, return, correctness).
     - Matches exam style.
     - Final check of the prompt: "Remember to follow MIPS calling convention and its register usage (just for your reference, you may not need to use all of these registers): The argument n is passed in register $4. The result (i.e., c) should be returned in $2. $8 to $15 are caller-saved temporary registers. $16 to $23 are callee-saved temporary registers. $29 is the stack pointer register. $31 stores the return address."
     - I used `$4`, `$2`, `$8`-`$11`, `$29` (not used), `$31`. Perfect.
     - I will output exactly the markdown.
     - Done. 
     - Generating. 
     - [Output Generation] -> *Proceeds*
