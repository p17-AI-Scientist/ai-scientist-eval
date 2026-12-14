# 1. MIPS implementation of `fib(n)`

Below is a fully‑commented MIPS implementation of the iterative Fibonacci algorithm given in the statement.  
The code respects the MIPS **calling convention**:

| Role | Register(s) | Usage in this routine |
|------|-------------|-----------------------|
| Argument | `$4` (`$a0`) | Input `n` |
| Return value | `$2` (`$v0`) | Output `c = F(n)` |
| Caller‑saved temporaries | `$8‑$15` (`$t0‑$t7`) | Held in the loop (`a`, `b`, `c`, loop counter) |
| Callee‑saved temporaries | `$16‑$23` (`$s0‑$s7`) | **Not used** (no need to preserve) |
| Stack pointer | `$29` (`$sp`) | Unchanged – the routine does not allocate stack space |
| Return address | `$31` (`$ra`) | Not saved because the routine never calls another function |

Because the algorithm is **purely iterative**, the routine never invokes another sub‑routine, so we do not need to push `$ra` (or any callee‑saved register) onto the stack.  The prologue/epilogue are therefore trivial.

---

## 1.1 Source code

```mips
            .text
            .globl fib
fib:        # -------------------------------------------------
            # Prologue – nothing to save (no stack frame needed)
            # -------------------------------------------------

            # -------------------------------------------------
            #  int a = 0;  int b = 1;
            #  int c = a + b;   // c = 1
            # -------------------------------------------------
            addi    $t0, $zero, 0      # $t0 ← a = 0
            addi    $t1, $zero, 1      # $t1 ← b = 1
            add     $t2, $t0, $t1      # $t2 ← c = a + b = 1

            # -------------------------------------------------
            #  while (n > 1) { … }
            #  n is in $a0 ($4)
            # -------------------------------------------------
while_loop:
            blez    $a0, done          # if n ≤ 0 -> exit (covers n==0)
            li      $t3, 1
            ble     $a0, $t3, done     # if n ≤ 1 -> exit (F(0)=0, F(1)=1)

            # body of the loop
            #   c = a + b;
            #   a = b;
            #   b = c;
            #   n--;
            #
            # Registers:
            #   $t0 = a
            #   $t1 = b
            #   $t2 = c (result of this iteration)
            #   $t3 = temporary (holds constant 1 for the decrement)
            # -------------------------------------------------
            add     $t2, $t0, $t1      # c = a + b
            move    $t0, $t1           # a = b
            move    $t1, $t2           # b = c
            addi    $a0, $a0, -1       # n = n‑1
            j       while_loop

done:       # -------------------------------------------------
            #  return c (which already holds the correct Fibonacci number)
            # -------------------------------------------------
            move    $v0, $t2           # $v0 ← c
            jr      $ra                # return
```

---

## 1.2 Explanation of each part  

### Prologue / Epilogue  
The routine does **not** call any other function, therefore it never clobbers `$ra`.  Consequently no stack frame is required and the prologue/epilogue consist only of a `jr $ra` return.

### Variable mapping  

| C variable | MIPS register | Reason |
|------------|---------------|--------|
| `a`        | `$t0` (`$8`)  | Temporary, lives only inside this routine |
| `b`        | `$t1` (`$9`)  | — |
| `c`        | `$t2` (`$10`) | Final result is placed here; later moved to `$v0` |
| loop counter `n` | `$a0` (`$4`) | Argument register, can be updated in‑place |
| constant `1` | `$t3` (`$11`) | Used for the `n‑1` decrement and the early‑exit test |

All chosen registers are **caller‑saved**, which is permissible because the function does not need to restore any values for its caller.

### Initialization  

```mips
addi $t0,$zero,0   # a = 0
addi $t1,$zero,1   # b = 1
add  $t2,$t0,$t1   # c = a+b = 1
```

These three instructions correspond directly to the first three lines of the C code.

### Loop condition  

The original loop runs **while (n > 1)**.  
Two tests are performed:

* `blez $a0, done` – catches `n ≤ 0` (the definition of Fibonacci for `n = 0` would be 0; returning the current `c` yields 0 because we never entered the loop).
* `ble $a0, $t3, done` – catches `n = 1`.  

Both conditions cause an early exit, leaving `$t2` unchanged, which is exactly the semantics of the C loop.

### Loop body  

```
add  $t2,$t0,$t1   # c = a + b
move $t0,$t1       # a = b
move $t1,$t2       # b = c
addi $a0,$a0,-1    # n = n‑1
```

These four instructions implement the three assignments and the loop‑counter decrement from the C program.  After the decrement, control jumps back to `while_loop` to test the condition again.

### Return  

```mips
move $v0,$t2   # place result in the designated return register
jr   $ra       # return to caller
```

`$v0` (`$2`) is the standard MIPS register for function results, satisfying the specification.

---

## 1.3 Correctness argument  

We prove by **loop invariant** that after each execution of the loop body (including the initial state before the first iteration) the registers hold:

* `$t0` = `F(k‑2)`   (previous Fibonacci number)
* `$t1` = `F(k‑1)`   (current Fibonacci number)
* `$t2` = `F(k)`    (next Fibonacci number)
* `$a0` = `n - (k‑1)` (remaining iterations)

where `k` is the original value of the input `n` minus the number of loop iterations already performed.

*Base case* (`k = 2` before the first test):  
The initialization sets `a = 0 = F(0)`, `b = 1 = F(1)` and `c = a+b = 1 = F(2)`.  
Thus the invariant holds for `k = 2` and `$a0` still equals the original `n`.

*Maintenance* – assume the invariant holds at the top of an iteration with current `k > 1`.  
The body computes `c = a + b`, which by the invariant is `F(k‑2)+F(k‑1) = F(k)`.  
Then `a` receives the old `b` (`F(k‑1)`) and `b` receives the new `c` (`F(k)`), so after the moves the registers contain exactly `F(k‑1)`, `F(k)`, and `F(k+1)` respectively.  
Finally `n` is decremented, i.e. `$a0` ← `$a0`‑1, which makes it equal to the original `n` minus the number of performed iterations, i.e. the new `k‑1`.  
Hence the invariant is preserved with `k` replaced by `k‑1`.

*Termination* – the loop stops when `$a0 ≤ 1`. At that moment the invariant tells us that `$t2` holds `F(k)` where `k` is either 0 or 1. In both cases `F(k) = c` is exactly the Fibonacci number for the original argument `n`. The routine then moves `$t2` into `$v0` and returns, delivering the correct result.

Thus the program computes `fib(n)` for all non‑negative integers `n`.

--- 

**End of answer.**
