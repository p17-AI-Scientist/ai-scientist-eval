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

# Question 2.A — MIPS Equivalent of Intel x86 REP MOVSB

## Register Mapping

| x86 register | Role               | MIPS register | MIPS ABI name |
|-------------|--------------------|---------------|---------------|
| ECX         | Repetition count   | `$1`          | `v0`          |
| ESI         | Source address     | `$2`          | `a0`          |
| EDI         | Destination address| `$3`          | `a1`          |
| —           | Temporary (byte)   | `$8` (`t0`)   | `t0`          |

We use `$8` (`t0`) as a temporary register to hold the single byte during the load–store sequence. We avoid clobbering any caller-saved registers that might overlap with the three operands.

## Behavior of REP MOVSB

The x86 instruction `REP MOVSB` performs the following in a loop repeated **ECX** times:

1. Load 1 byte from memory address **ESI**.
2. Store that byte to memory address **EDI**.
3. Increment **ESI** by 1.
4. Increment **EDI** by 1.
5. Decrement **ECX** by 1.
6. If **ECX ≠ 0**, repeat from step 1.

When **ECX = 0** initially, the instruction is a no-op (the loop body executes zero times).

## MIPS Assembly Implementation

```mips
    # REP MOVSB: copy $1 bytes from memory at $2 to memory at $3
    #   $1 = ECX (byte count)
    #   $2 = ESI (source pointer)
    #   $3 = EDI (destination pointer)

loop:
    lb      $8, 0($2)        # Load 1 byte from [ESI]  → $8
    sb      $8, 0($3)        # Store 1 byte to [EDI]
    addi    $2, $2, 1        # ESI++
    addi    $3, $3, 1        # EDI++
    addi    $1, $1, -1       # ECX--
    bne     $1, $zero, loop  # If ECX ≠ 0, repeat
```

## Correctness Argument

We prove correctness by showing that each MIPS instruction faithfully implements one step of the REP MOVSB semantics, and that the loop structure reproduces the repeat-until-zero behaviour.

### Instruction-by-instruction correspondence

| x86 step                  | MIPS instruction        | Effect                                                |
|---------------------------|-------------------------|-------------------------------------------------------|
| Load 1 byte from [ESI]    | `lb $8, 0($2)`          | Reads 1 byte from address in `$2`; zero-extends to 32 bits into `$8`. |
| Store 1 byte to [EDI]     | `sb $8, 0($3)`          | Writes the lowest 8 bits of `$8` to address in `$3`.  |
| Increment ESI by 1        | `addi $2, $2, 1`        | `$2 ← $2 + 1`.                                        |
| Increment EDI by 1        | `addi $3, $3, 1`        | `$3 ← $3 + 1`.                                        |
| Decrement ECX by 1        | `addi $1, $1, -1`       | `$1 ← $1 - 1`.                                        |
| Repeat while ECX ≠ 0      | `bne $1, $zero, loop`   | Branches to `loop` if `$1 ≠ 0`.                       |

- `lb` (Load Byte) reads exactly 1 byte from memory, matching the "move one byte" semantics.
- `sb` (Store Byte) writes exactly 1 byte to memory, matching "to memory at address EDI".
- The `addi` instructions perform unsigned byte-aligned pointer increments, which is the correct behaviour since MOVSB operates on byte granularity.
- The branch `bne $1, $zero, loop` terminates when ECX reaches 0, reproducing the REP prefix's count-controlled repetition.

### Edge case: ECX = 0

If `$1` is 0 when `loop` is first reached, `addi` decrements it to −1, and `bne $1, $zero, loop` still branches because −1 ≠ 0. **However**, this is incorrect for ECX = 0.

**Correction:** We must check the count *before* entering the loop body. The correct implementation is:

```mips
    # REP MOVSB: copy $1 bytes from memory at $2 to memory at $3
    #   $1 = ECX (byte count)
    #   $2 = ESI (source pointer)
    #   $3 = EDI (destination pointer)

    beq     $1, $zero, done    # If ECX == 0, skip the loop entirely

loop:
    lb      $8, 0($2)          # Load 1 byte from [ESI]
    sb      $8, 0($3)          # Store 1 byte to [EDI]
    addi    $2, $2, 1          # ESI++
    addi    $3, $3, 1          # EDI++
    addi    $1, $1, -1         # ECX--
    bne     $1, $zero, loop    # If ECX ≠ 0, repeat

done:
```

### Revised instruction-by-instruction correspondence

| x86 step                        | MIPS instruction        | Effect                                                |
|---------------------------------|-------------------------|-------------------------------------------------------|
| (initial) If ECX = 0, no-op     | `beq $1, $zero, done`   | Branches past loop if count is zero.                  |
| Load 1 byte from [ESI]          | `lb $8, 0($2)`          | Reads 1 byte from address in `$2`.                    |
| Store 1 byte to [EDI]           | `sb $8, 0($3)`          | Writes 1 byte to address in `$3`.                     |
| Increment ESI by 1              | `addi $2, $2, 1`        | `$2 ← $2 + 1`.                                        |
| Increment EDI by 1              | `addi $3, $3, 1`        | `$3 ← $3 + 1`.                                        |
| Decrement ECX by 1              | `addi $1, $1, -1`       | `$1 ← $1 - 1`.                                        |
| Repeat while ECX ≠ 0            | `bne $1, $zero, loop`   | Branches to `loop` if `$1 ≠ 0`.                       |

The `beq` at the top handles the ECX = 0 edge case correctly: the loop body is skipped entirely, producing a no-op, which matches x86 REP MOVSB semantics.

## Code Size

The corrected implementation uses **8 instructions** and **8 words of code** (32 bytes on a standard 32-bit MIPS with 4-byte instructions). This is minimal: each byte of the source block requires at least one load, one store, two pointer increments, one decrement, and one conditional branch — all eight instructions are necessary for correctness.

In contrast, Intel's REP MOVSB is a single instruction (typically 1–2 bytes depending on encoding). This highlights the instruction-set architecture (ISA) design philosophy: complex ISAs like x86 pack common operations into single instructions, while simpler ISAs like MIPS require more instructions to achieve the same effect.
