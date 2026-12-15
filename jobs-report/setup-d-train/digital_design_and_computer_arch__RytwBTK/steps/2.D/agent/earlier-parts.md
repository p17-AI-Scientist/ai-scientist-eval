# Earlier parts of this exam question

This question has earlier parts, already answered. The parts below were judged relevant to the part you are answering now. Each gives that part's question and the answer that was submitted for it. The problem setup they establish applies to your part too. Earlier parts not shown were judged irrelevant; do not assume they did not exist.

## Earlier part 2

# Question 2: MIPS Assembly for REP MOVSB

## Problem context

MIPS is a simple ISA. Complex ISAs—such as Intel's x86—often use one instruction to perform the function of many instructions in a simple ISA. Here you will implement the MIPS equivalent for a single Intel x86 instruction, REP MOVSB, which is specified as follows.

The REP MOVSB instruction uses three fixed x86 registers: ECX (count), ESI (source), and EDI (destination). The “repeat” (REP) prefix on the instruction indicates that it will repeat ECX times. Each iteration, it moves one byte from memory at address ESI to memory at address EDI, and then increments both pointers by one. Thus, the instruction copies ECX bytes from address ESI to address EDI.

## Question 2.A (10 points)

Write the corresponding assembly code in MIPS ISA that accomplishes the same function as this instruction. You can use any general purpose register. Indicate which MIPS registers you have chosen to correspond to the x86 registers used by REP MOVSB. Try to minimize code size as much as possible.

Assume: $1 = ECX, $2 = ESI, $3 = EDI

## How to submit

Write your complete answer to `/app/answers/2.A.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 2

# Question 2.A – MIPS implementation of `REP MOVSB`

**Mapping of x86 → MIPS registers**

| x86 register | Role | MIPS register used |
|--------------|------|--------------------|
| **ECX**      | loop counter (bytes to copy) | `$1` |
| **ESI**      | source address                | `$2` |
| **EDI**      | destination address           | `$3` |

We need a temporary register to hold the byte that is loaded from memory; `$4` is used for that purpose.

---

## Minimal MIPS assembly

```mips
    # $1 = ECX (count)
    # $2 = ESI (source address)
    # $3 = EDI (destination address)
    # $4 = temporary byte

    beq   $1, $zero, done      # if count == 0, nothing to do
loop:
    lbu   $4, 0($2)            # load one byte from source
    sb    $4, 0($3)            # store it to destination
    addiu $2, $2, 1            # advance source pointer
    addiu $3, $3, 1            # advance destination pointer
    addiu $1, $1, -1           # decrement counter
    bne   $1, $zero, loop      # repeat while counter ≠ 0
done:
```

### Reasoning
1. **Loop control** – `ECX` is the iteration count.  The branch `bne $1, $zero, loop` (or `bgtz`) repeats exactly `ECX` times because we decrement `$1` after each byte copy.
2. **Byte transfer** – `lbu` loads an unsigned byte from the address in `$2`; `sb` stores that byte to the address in `$3`.  This mirrors the semantics of `MOVSB` (byte‑wise move).
3. **Pointer increment** – `addiu $2,$2,1` and `addiu $3,$3,1` correspond to the automatic post‑increment of `ESI` and `EDI` performed by the x86 instruction.
4. **Size minimisation** – Only one temporary register (`$4`) is introduced.  The loop has a single branch instruction (`bne`) and the only extra instruction is the initial zero‑count check (`beq`).  All operations are single‑cycle integer instructions, giving the smallest realistic code size for the required behaviour.

The code therefore implements the exact behaviour of `REP MOVSB` using the supplied register mapping while keeping the instruction count to a minimum.

## Earlier part 4

## Question 2.C (10 points)

Assume the contents of the x86 register file are as follows before the execution of the REP MOVSB:

```
EAX: 0xccccaaaa
EBP: 0x00002222
ECX: 0xFEE1DEAD
EDX: 0xfeed4444
ESI: 0xdecaffff
EDI: 0xdeaddeed
EBP: 0xe0000000
ESP: 0xe0000000
```

Now, consider the MIPS assembly code you wrote in (a). How many total instructions will be executed by your code to accomplish the same fuction as the single REP MOVSB in x86 accomplishes for the given register state?

## How to submit

Write your complete answer to `/app/answers/2.C.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 4

# Question 2.C – Instruction count for the MIPS translation of `REP MOVSB`

**Register state before the x86 `REP MOVSB`**
```
EAX = 0xccccaaaa   (unused)
EBP = 0x00002222   (unused)
ECX = 0xFEE1DEAD   ; loop count
EDX = 0xfeed4444   (unused)
ESI = 0xdecaffff   ; source address
EDI = 0xdeaddeed   ; destination address
ESP = 0xe0000000   (unused)
```
Only **ECX**, **ESI**, and **EDI** affect the behaviour of `REP MOVSB`; the other registers are irrelevant for the instruction count.

## 1. MIPS code from part 2.A
```mips
    beq   $1, $zero, done      # 1 – test for zero count
loop:
    lbu   $4, 0($2)            # 2 – load a byte from source
    sb    $4, 0($3)            # 3 – store the byte to destination
    addiu $2, $2, 1            # 4 – src pointer++
    addiu $3, $3, 1            # 5 – dst pointer++
    addiu $1, $1, -1           # 6 – count--
    bne   $1, $zero, loop      # 7 – branch if more bytes remain
done:
```
* `$1` holds **ECX** (the iteration count).
* `$2` holds **ESI** (source address).
* `$3` holds **EDI** (destination address).
* `$4` is a temporary register for the loaded byte.

## 2. Instructions executed per loop iteration
During each loop round the processor executes **six** instructions:
1. `lbu`   – load a byte
2. `sb`    – store the byte
3. `addiu` – increment source pointer
4. `addiu` – increment destination pointer
5. `addiu` – decrement the counter
6. `bne`   – test the counter and possibly branch back
The branch `bne` is executed **every** iteration, including the final one that falls through to `done`.

## 3. Total number of loop iterations
The loop repeats exactly `ECX` times.  With the supplied register value:
```
ECX = 0xFEE1DEAD = 4 276 215 469 (decimal)
```
Hence the loop body runs **N = 4 276 215 469** times.

## 4. Overall instruction count
* One‑time instruction before the loop: `beq $1,$zero,done` → **1** instruction.
* Loop body: **6 × N** instructions.

```
Total = 1 + 6·N = 1 + 6·4,276,215,469 = 25,657,292,815 instructions
```

## 5. Answer
The MIPS implementation will execute **25 657 292 815** individual instructions to perform the same work as the single x86 `REP MOVSB` given the register contents above.
