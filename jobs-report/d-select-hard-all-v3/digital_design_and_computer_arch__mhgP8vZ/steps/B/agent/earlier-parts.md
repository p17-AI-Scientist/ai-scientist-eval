# Earlier parts of this exam question

This question has earlier parts, already answered. The parts below were judged relevant to the part you are answering now. Each gives that part's question and the answer that was submitted for it. The problem setup they establish applies to your part too. Earlier parts not shown were judged irrelevant; do not assume they did not exist.

## Earlier part 1

You are taking a written university "Digital Design and Computer Architecture" exam.

# Topic: Performance Evaluation (II) (40 points)

## Problem context

A multi-cycle processor $P1$ executes load instructions in 10 cycles, store instructions in 8 cycles, arithmetic instructions in 4 cycles, and branch instructions in 4 cycles. Consider an application $A$ where 20% of all instructions are load instructions, 20% of all instructions are store instructions, 50% of all instructions are arithmetic instructions, and 10% of all instructions are branch instructions.

## Question A (10 points)

What is the CPI of application $A$ when executing on processor $P1$? Show your work.

## How to submit

Write your complete answer to `/app/answers/A.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 1

The CPI (Cycles Per Instruction) is calculated as the weighted average of the cycles taken by each type of instruction, weighted by the frequency of each instruction type in the application.

Given:
- Load instructions: 20% of all instructions, 10 cycles each
- Store instructions: 20% of all instructions, 8 cycles each
- Arithmetic instructions: 50% of all instructions, 4 cycles each
- Branch instructions: 10% of all instructions, 4 cycles each

The CPI is calculated as follows:

CPI = (Percentage of Load Instructions × Cycles for Load) + (Percentage of Store Instructions × Cycles for Store) + (Percentage of Arithmetic Instructions × Cycles for Arithmetic) + (Percentage of Branch Instructions × Cycles for Branch)

Substituting the given values:

CPI = (0.20 × 10) + (0.20 × 8) + (0.50 × 4) + (0.10 × 4)

Calculating each term:

CPI = 2 + 1.6 + 2 + 0.4

Adding these values together:

CPI = 6

Therefore, the CPI of application A when executing on processor P1 is 6.
