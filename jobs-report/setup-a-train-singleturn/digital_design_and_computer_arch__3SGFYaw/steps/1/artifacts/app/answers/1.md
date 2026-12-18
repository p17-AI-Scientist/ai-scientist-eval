**/app/answers/1.md**

```markdown
# MIPS implementation of `int fib(int n)`

The C‐like reference implementation  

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

is translated into MIPS while respecting the **MIPS32 ABI**:

| Role                | Register | ABI class |
|---------------------|----------|-----------|
| argument *n*        | `$a0` (`$4`) | caller‑saved |
| return value *c*    | `$v0` (`$2`) | caller‑saved |
| temporaries (`a,b,c,n`) | `$t0 – $t3` (`$8‑$11`) | caller‑saved |
| return address      | `$ra` (`$31`) | saved automatically by `jal` |
| stack pointer       | `$sp` (`$29`) | callee‑saved |

The function does **not** call any other routine, therefore it does **not** need to preserve any callee‑saved registers (`$s0‑$s7`) or the return address on the stack.  
Only the temporary registers (`$t0‑$t3`) are used to hold the loop variables.

---

## Assembly listing

```asm
        .text
        .globl fib
fib:                                    # int fib(int n)
        # -------------------------------------------------
        # Prologue (none needed – no callee‑saved registers)
        # -------------------------------------------------

        # $a0 contains the argument n
        move    $t3, $a0          # t3 = n  (loop counter)

        li      $t0, 0            # t0 = a = 0
        li      $t1, 1            # t1 = b = 1

        add     $t2, $t0, $t1     # t2 = c = a + b = 1  (initial value)

        # -------------------------------------------------
        # while (n > 1) { … }
        # -------------------------------------------------
fib_loop:
        blez    $t3, fib_done     # if n <= 0 (should not happen) exit
        li      $t4, 1
        bgt     $t3, $t4, fib_body
        j       fib_done          # n <= 1 → skip loop, result already in c

fib_body:
        # c = a + b
        add     $t2, $t0, $t1

        # a = b
        move    $t0, $t1

        # b = c
        move    $t1, $t2

        # n--
        addi    $t3, $t3, -1

        bgt     $t3, $t4, fib_loop # continue while n > 1

fib_done:
        # -------------------------------------------------
        # Epilogue
        # -------------------------------------------------
        move    $v0, $t2          # return value c
        jr      $ra               # return to caller
```

### Explanation of the code

| Line(s) | Reasoning |
|---------|-----------|
| `move $t3, $a0` | Copy the argument to a temporary so we can freely modify the loop counter without destroying the caller’s `$a0`. |
| `li $t0,0` / `li $t1,1` | Initialise the two preceding Fibonacci numbers `a` and `b`. |
| `add $t2,$t0,$t1` | Compute the first `c = a + b = 1`. (`c` will be overwritten at each loop iteration.) |
| `fib_loop:` – `blez $t3, fib_done` | Guard against non‑positive inputs; the specification guarantees `n ≥ 1`, but the extra check makes the routine robust. |
| `li $t4,1` / `bgt $t3,$t4,fib_body` | The loop executes only while `n > 1`. If `n` is `0` or `1` we skip the loop entirely and return the pre‑computed `c` (which equals `1` for `n = 1`). |
| `add $t2,$t0,$t1` | `c = a + b` – the core Fibonacci recurrence. |
| `move $t0,$t1` / `move $t1,$t2` | Advance the pair (`a`,`b`) for the next iteration: `a` becomes the old `b`, `b` becomes the newly computed `c`. |
| `addi $t3,$t3,-1` | Decrement the loop counter (`n--`). |
| `bgt $t3,$t4,fib_loop` | Continue looping while the updated `n` is still greater than `1`. |
| `move $v0,$t2` | Place the final Fibonacci number in `$v0` as required by the ABI. |
| `jr $ra` | Return to the caller. |

### Correctness argument

We prove, by induction on the loop iterations, that after each execution of the loop body the registers hold the invariant:

> **Invariant** (just before the test `bgt $t3,$t4,fib_loop`):
> 
> *`$t0` = F(k‑1)*, *`$t1` = F(k)*, *`$t2` = F(k+1)*, and *`$t3` = n – (k‑1)*, where *k* is the number of completed iterations (starting from *k = 1* after the first evaluation of `c = a + b`).  

**Base case (k = 1).**  
Before the first iteration we have  
`$t0 = 0 = F(0)`, `$t1 = 1 = F(1)`, `$t2 = 1 = F(2)`, and `$t3 = n`.  
Thus the invariant holds with *k = 0* (no iteration yet). After the first execution of the loop body (`c = a + b` etc.) we obtain `$t0 = F(1)`, `$t1 = F(2)`, `$t2 = F(3)` and `$t3 = n‑1`, i.e. the invariant with *k = 1*.

**Inductive step.** Assume the invariant holds for some *k* (≥1) with `n‑(k‑1) > 1`. The loop body computes  

* `$t2 ← $t0 + $t1 = F(k‑1) + F(k) = F(k+1)` (by the definition of Fibonacci).  
* `$t0 ← $t1 = F(k)`  
* `$t1 ← $t2 = F(k+1)`  

and decrements `$t3` (`n‑(k‑1) → n‑k`). Hence after the body we have  

`$t0 = F(k)`, `$t1 = F(k+1)`, `$t2 = F(k+2)`, `$t3 = n‑k`,  
which is exactly the invariant with *k←k+1*.  

Thus the invariant is preserved.

When the loop exits we have `n‑(k‑1) ≤ 1`, i.e. `k = n‑1` or `k = n`. In both cases `$t2 = F(n)` (the case `k = n‑1` yields `F(n)` after the final body execution, the case `k = n` means the loop never ran and `$t2` was pre‑initialised to `F(2)=1`, which is correct for `n=1`). The routine returns `$t2` in `$v0`, therefore the function returns the correct Fibonacci number `F(n)`.

### Compliance with the calling convention

| Item | How it is satisfied |
|------|----------------------|
| **Argument passing** | Input `n` is read from `$a0` (`$4`). |
| **Result** | Returned in `$v0` (`$2`). |
| **Caller‑saved temporaries** | Only `$t0‑$t3` are used; they are caller‑saved, so the caller must assume they are clobbered – exactly as per the ABI. |
| **Callee‑saved registers** | None are touched; consequently no stack frame is needed. |
| **Stack pointer `$sp`** | Remains unchanged (`$sp` is not modified). |
| **Return address** | The function ends with `jr $ra`; `$ra` contains the address saved by the caller’s `jal fib`. |
| **Alignment** | No stack space is allocated, so alignment constraints are trivially met. |

The code therefore obeys the MIPS calling convention and correctly computes the Fibonacci number.
