**/app/answers/2.C.md**

---

### Registers before the operation  

The problem tells us that the three registers used by the MIPS routine are already loaded:

| MIPS register | x86 register | Value (hex) |
|---------------|--------------|-------------|
| `$1`          | `ECX`        | `0xFEE1DEAD` |
| `$2`          | `ESI`        | `0xdecaffff` |
| `$3`          | `EDI`        | `0xdeaddeed` |

All other registers are irrelevant for the loop.

---

## 1.  How the MIPS routine works (re‑statement)

```
bgtz   $1, Lcopy      # 1. test ECX > 0                (executed once)
jr     $ra            # 1. return if ECX == 0

Lcopy:
    lb   $t0, 0($2)   # 2. load a byte from [ESI]
    sb   $t0, 0($3)   # 3. store the byte to [EDI]
    addiu $2,$2,1    # 4. ++ESI
    addiu $3,$3,1    # 5. ++EDI
    addiu $1,$1,-1   # 6. --ECX
    bgtz $1, Lcopy   # 7. loop‑back test (executed each iteration)
jr $ra                # 8. final return
```

The loop body therefore consists of **six** instructions (items 2‑7).  
The *initial* `bgtz $1, Lcopy` is executed **once** before any iteration, and the final `jr $ra` is executed **once** after the loop terminates.

---

## 2.  Number of executions as a function of `ECX`

Let  

*`N = ECX`* = the initial value of `$1`.  

The execution count `I(N)` is:

\[
I(N)=
\underbrace{1}_{\text{initial bgtz}} \;+\;
\underbrace{6N}_{\text{six instructions per iteration}} \;+\;
\underbrace{1}_{\text{final jr}} \;=\; 2 + 6N .
\]

The `bgtz` at the end of the *last* iteration is already counted inside the `6N` term (it is executed, but the branch is **not** taken).

---

## 3.  Plugging in the concrete value of `ECX`

\[
N = 0x\text{FEE1DEAD}.
\]

### Converting `0xFEE1DEAD` to decimal  

\[
\begin{aligned}
0x\text{FEE1DEAD}
&= 0x\text{FEE1}\times 2^{16}+0x\text{DEAD} \\
&= (0x\text{FEE1}=65249)\times 65536 + (0x\text{DEAD}=57005) \\
&= 4\,276\,158\,464 + 57\,005 \\
&= 4\,276\,215\,469 .
\end{aligned}
\]

Thus  

\[
\begin{aligned}
I(N) &= 2 + 6 \times 4\,276\,215\,469 \\
     &= 2 + 25\,657\,292\,814 \\
     &= \boxed{25\,657\,292\,816\text{ instructions}} .
\end{aligned}
\]

(If one prefers to keep the answer in hexadecimal, `6 × 0xFEE1DEAD = 0x3F977D5A6`, and adding `2` gives `0x3F977D5A8`.)

---

## 4.  Summary  

* The MIPS routine executes **one** initial branch, **six** instructions for each of the `ECX = 0xFEE1DEAD` iterations, and **one** final return.  
* Hence the total number of executed instructions is  

\[
\boxed{2 + 6 \times 0x\text{FEE1DEAD}= 25\,657\,292\,816\text{ instructions}} .
\]

This massive count illustrates the classic trade‑off between a compact, micro‑coded complex ISA instruction (`REP MOVSB` = 2 bytes, 1 instruction) and a simple RISC ISA that must implement the same functionality with an explicit loop.
