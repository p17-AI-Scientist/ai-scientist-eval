**Answer: `/app/answers/2.C.md`**

---

### 2.C – Number of MIPS instructions executed

#### 1.  The MIPS code from part 2.A  

In part 2.A we chose the following (minimal‑size) MIPS loop that implements the semantics of **REP MOVSB**.  
The mapping of the x86 registers to MIPS registers is given in the problem statement:

| x86 register | MIPS register |
|--------------|---------------|
| ECX          | $1            |
| ESI          | $2            |
| EDI          | $3            |

```mips
    beq   $1, $zero, done        # if count == 0 skip the loop
loop:
    lb    $t0, 0($2)             # load byte from source   (ESI)
    sb    $t0, 0($3)             # store byte to dest.     (EDI)
    addiu $2, $2, 1              # ESI++
    addiu $3, $3, 1              # EDI++
    addiu $1, $1, -1             # ECX--
    bne   $1, $zero, loop        # repeat while ECX ≠ 0
done:
```

*The loop contains six “data‑manipulation” instructions (`lb`, `sb`, two `addiu`s, the decrement of `$1`, and the branch `bne`).*  
The only instruction that is **not** part of the repeating body is the initial `beq` that checks whether the count is zero.

#### 2.  How many times is each instruction executed?

The value of the x86 register **ECX** before the operation is  

```
ECX = 0xFEE1DEAD
```

Converting this hexadecimal constant to decimal:

\[
\begin{aligned}
0xFEE1DEAD
&= (((0xFE \times 256) + 0xE1) \times 256 + 0xDE) \times 256 + 0xAD \\
&= 4{,}276{,}215{,}469 .
\end{aligned}
\]

Hence the loop will iterate **N = 4 276 215 469** times.

* **Initial test** – The `beq $1,$zero,done` is executed exactly **once** (it always falls through because ECX ≠ 0).  
* **Loop body** – For every iteration we execute the six data‑operations plus the branch‑back instruction `bne`. That is **7 instructions per iteration**.  
  The branch is executed on every iteration, including the final one where it evaluates false and exits the loop.

Therefore the total number of executed MIPS instructions is

\[
\text{total} = 1\;(\text{initial beq}) \;+\; 7 \times N .
\]

Plugging in the value of *N*:

\[
\begin{aligned}
\text{total}
&= 1 + 7 \times 4{,}276{,}215{,}469 \\
&= 1 + 29{,}933{,}508{,}283 \\
&= \boxed{29{,}933{,}508{,}284\ \text{instructions}} .
\end{aligned}
\]

#### 3.  Summary

- The MIPS implementation executes **29 933 508 284** instructions for the given register state.  
- This huge count is the direct consequence of the fact that a single x86 **REP MOVSB** (which occupies only 2 bytes) expands to a loop that must be executed once per byte copied, and each iteration of the MIPS loop comprises seven individual instructions.  

--- 

*All reasoning steps are shown explicitly, and the answer follows the format required for the file `/app/answers/2.C.md`.*
