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

# Answer to Question A (Performance Evaluation)

**Processor description (P1)**
- Load instruction latency: **10 cycles**
- Store instruction latency: **8 cycles**
- Arithmetic instruction latency: **4 cycles**
- Branch instruction latency: **4 cycles**

**Application A instruction mix**
- Load: 20 % (0.20)
- Store: 20 % (0.20)
- Arithmetic: 50 % (0.50)
- Branch: 10 % (0.10)

### CPI calculation
The average cycles per instruction (CPI) is the weighted sum of the cycles for each instruction type:

\[
\text{CPI} = \sum_i \text{frequency}_i \times \text{cycles}_i
\]

Plugging in the numbers:

- Load: 0.20 \times 10 = **2.0**
- Store: 0.20 \times 8 = **1.6**
- Arithmetic: 0.50 \times 4 = **2.0**
- Branch: 0.10 \times 4 = **0.4**

Adding them together:

\[
\text{CPI} = 2.0 + 1.6 + 2.0 + 0.4 = **6.0**
\]

### Result
The **CPI of application A on processor P1 is 6.0 cycles per instruction**.

---
*All calculations were performed using Python 3 to avoid manual arithmetic errors.*
