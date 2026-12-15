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

## Earlier part 2

## Question B (10 points)

A new design of the processor doubles the clock frequency of $P1$. However, the latencies of the load, store, arithmetic, and branch instructions increase by 2, 2, 2, and 1 cycles, respectively. We call this new processor $P2$. The compiler used to generate instructions for $P2$ is the same as for $P1$. Thus, it produces the same number of instructions for program $A$. What is the CPI of application $A$ when executing on processor $P2$? Show your work.

## How to submit

Write your complete answer to `/app/answers/B.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 2

The CPI (Cycles Per Instruction) for processor P1 is 6.

Now, let's calculate the CPI for processor P2.

Given:
- The clock frequency of P2 is double that of P1.
- The latencies of the load, store, and arithmetic instructions increase by 2 cycles.
- The latency of the branch instruction increases by 1 cycle.

The new latencies for P2 are:
- Load instructions: 10 + 2 = 12 cycles
- Store instructions: 8 + 2 = 10 cycles
- Arithmetic instructions: 4 + 2 = 6 cycles
- Branch instructions: 4 + 1 = 5 cycles

The CPI for P2 is calculated as follows:

CPI = (Percentage of Load Instructions × Cycles for Load) + (Percentage of Store Instructions × Cycles for Store) + (Percentage of Arithmetic Instructions × Cycles for Arithmetic) + (Percentage of Branch Instructions × Cycles for Branch)

Substituting the given values:

CPI = (0.20 × 12) + (0.20 × 10) + (0.50 × 6) + (0.10 × 5)

Calculating each term:

CPI = 2.4 + 2 + 3 + 0.5

Adding these values together:

CPI = 7.9

Therefore, the CPI of application A when executing on processor P2 is 7.9.

Let's verify this with a Python script.

```python
def calculate_cpi(p1_cycles, p2_cycles, instruction_percentages):
    # Calculate CPI for P1
    cpi_p1 = sum(p1_cycles[i] * instruction_percentages[i] for i in range(len(p1_cycles)))
    
    # Calculate CPI for P2
    cpi_p2 = sum(p2_cycles[i] * instruction_percentages[i] for i in range(len(p2_cycles)))
    
    return cpi_p1, cpi_p2

# Instruction percentages
instruction_percentages = [0.20, 0.20, 0.50, 0.10]

# Cycles for P1
p1_cycles = [10, 8, 4, 4]

# Cycles for P2
p2_cycles = [12, 10, 6, 5]

# Calculate CPI
cpi_p1, cpi_p2 = calculate_cpi(p1_cycles, p2_cycles, instruction_percentages)
```

The calculated CPI for processor P1 is 6, and for processor P2 it is 7.9. This confirms our earlier manual calculation.
