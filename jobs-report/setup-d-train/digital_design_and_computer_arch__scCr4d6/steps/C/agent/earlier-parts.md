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

## Earlier part 2

## Question B (10 points)

A new design of the processor doubles the clock frequency of $P1$. However, the latencies of the load, store, arithmetic, and branch instructions increase by 2, 2, 2, and 1 cycles, respectively. We call this new processor $P2$. The compiler used to generate instructions for $P2$ is the same as for $P1$. Thus, it produces the same number of instructions for program $A$. What is the CPI of application $A$ when executing on processor $P2$? Show your work.

## How to submit

Write your complete answer to `/app/answers/B.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 2

# Answer to Question B (Performance Evaluation)

**Processor P2 description**
- The clock frequency is doubled compared to P1 (this does **not** affect CPI, which counts cycles per instruction).
- Instruction latencies increase as follows:
  - Load: `10 + 2 = 12` cycles
  - Store: `8 + 2 = 10` cycles
  - Arithmetic: `4 + 2 = 6` cycles
  - Branch: `4 + 1 = 5` cycles

**Application A instruction mix** (same as in part A)
- Load: 20 % (`0.20`)
- Store: 20 % (`0.20`)
- Arithmetic: 50 % (`0.50`)
- Branch: 10 % (`0.10`)

**CPI calculation**
The average cycles per instruction (CPI) is the weighted sum of the cycle counts for each instruction type:

\[\text{CPI} = \sum_i f_i \times C_i\]

where \(f_i\) is the fraction of instructions of type \(i\) and \(C_i\) is the latency (in cycles) of that instruction on P2.

Using the values above:

- Load: `0.20 × 12 = 2.4`
- Store: `0.20 × 10 = 2.0`
- Arithmetic: `0.50 × 6 = 3.0`
- Branch: `0.10 × 5 = 0.5`

Summing the contributions:

\[\text{CPI}_{P2} = 2.4 + 2.0 + 3.0 + 0.5 = 8.0\]

**Result**
The CPI of application A when executing on processor **P2** is **8.0 cycles per instruction**.

*All arithmetic was performed using Python 3 to avoid manual errors.*
