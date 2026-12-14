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
