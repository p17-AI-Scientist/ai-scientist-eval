# Earlier parts of this exam question

This question has earlier parts, already answered. The parts below were judged relevant to the part you are answering now. Each gives that part's question and the answer that was submitted for it. The problem setup they establish applies to your part too. Earlier parts not shown were judged irrelevant; do not assume they did not exist.

## Earlier part 1

You are taking a written university "Digital Design and Computer Architecture" exam.

# Topic: Performance Evaluation (I) (21 points)

## Problem context

Your job is to evaluate the potential performance of two processors, each implementing a different ISA. The evaluation is based on its performance on a particular benchmark. On the processor implementing ISA $A$, the best compiled code for this benchmark performs at the rate of 10 IPC. That processor has a 500 MHz clock. On the processor implementing ISA $B$, the best compiled code for this benchmark performs at the rate of 2 IPC. That processor has a 600 MHz clock.

## Question A (10 points)

What is the performance in Millions of Instructions per Second (MIPS) of the processor implementing ISA $A$?

## How to submit

Write your complete answer to `/app/answers/A.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 1

# Question A: Performance of ISA A Processor in MIPS

## Given

- **Clock rate** of the ISA A processor: 500 MHz = 500 × 10⁶ cycles/s
- **Instructions per cycle (IPC)**: 10 instructions/cycle

## Definition

MIPS stands for *Millions of Instructions Per Second*. It is computed as:

$$\text{MIPS} = \frac{\text{Instruction Count}}{\text{Execution Time} \times 10^6}$$

Equivalently, using the relationship between clock rate, IPC, and instruction throughput:

$$\text{MIPS} = \frac{\text{Clock Rate (cycles/s)} \times \text{IPC}}{10^6}$$

## Calculation

Substituting the given values for the ISA A processor:

1. Clock rate = 500 MHz = 500 × 10⁶ cycles/s
2. IPC = 10 instructions/cycle

$$\text{MIPS}_A = \frac{500 \times 10^6 \text{ cycles/s} \times 10 \text{ instructions/cycle}}{10^6}$$

$$\text{MIPS}_A = \frac{5000 \times 10^6 \text{ instructions/s}}{10^6}$$

$$\text{MIPS}_A = 5000$$

## Answer

**The performance of the ISA A processor is 5000 MIPS.**

## Earlier part 2

## Question B (10 points)

What is the performance in MIPS of the processor implementing ISA $B$?

## How to submit

Write your complete answer to `/app/answers/B.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 2

# Question B: Performance of ISA B Processor in MIPS

## Given

- **Clock rate** of the ISA B processor: 600 MHz = 600 × 10⁶ cycles/s
- **Instructions per cycle (IPC)**: 2 instructions/cycle

## Definition

MIPS stands for *Millions of Instructions Per Second*. It is computed as:

$$\text{MIPS} = \frac{\text{Instruction Count}}{\text{Execution Time} \times 10^6}$$

Equivalently, using the relationship between clock rate, IPC, and instruction throughput:

$$\text{MIPS} = \frac{\text{Clock Rate (cycles/s)} \times \text{IPC}}{10^6}$$

## Calculation

Substituting the given values for the ISA B processor:

1. Clock rate = 600 MHz = 600 × 10⁶ cycles/s
2. IPC = 2 instructions/cycle

$$\text{MIPS}_B = \frac{600 \times 10^6 \text{ cycles/s} \times 2 \text{ instructions/cycle}}{10^6}$$

$$\text{MIPS}_B = \frac{1200 \times 10^6 \text{ instructions/s}}{10^6}$$

$$\text{MIPS}_B = 1200$$

## Answer

**The performance of the ISA B processor is 1200 MIPS.**
