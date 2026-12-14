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

# Question A — CPI of Application A on Processor P1 (10 points)

## Solution

The **CPI (Cycles Per Instruction)** of a program running on a multi-cycle processor is defined as the **weighted average** of the number of cycles each instruction type takes, where the weights are the fractions (percentages) of each instruction type in the program's instruction mix.

Formally:

$$
\text{CPI} = \sum_{i} f_i \cdot \text{CPI}_i
$$

where $f_i$ is the fraction of instruction type $i$ and $\text{CPI}_i$ is the cycle count for instruction type $i$.

### Given data

| Instruction type | Cycle count ($\text{CPI}_i$) | Fraction ($f_i$) |
|---|---|---|
| Load               | 10                   | 20% = 0.20 |
| Store              | 8                    | 20% = 0.20 |
| Arithmetic         | 4                    | 50% = 0.50 |
| Branch             | 4                    | 10% = 0.10 |

We verify that the fractions sum to 1:

$$
0.20 + 0.20 + 0.50 + 0.10 = 1.00 \quad \checkmark
$$

### Calculation

Applying the formula:

$$
\begin{align*}
\text{CPI} &= f_{\text{load}} \cdot \text{CPI}_{\text{load}}
           + f_{\text{store}} \cdot \text{CPI}_{\text{store}}
           + f_{\text{arith}} \cdot \text{CPI}_{\text{arith}}
           + f_{\text{branch}} \cdot \text{CPI}_{\text{branch}} \\[6pt]
&= 0.20 \times 10 \;+\; 0.20 \times 8 \;+\; 0.50 \times 4 \;+\; 0.10 \times 4 \\[6pt]
&= 2.00 \;+\; 1.60 \;+\; 2.00 \;+\; 0.40 \\[6pt]
&= 6.00
\end{align*}
$$

### Answer

$$
\boxed{\text{CPI} = 6.0}
$$

## Earlier part 2

## Question B (10 points)

A new design of the processor doubles the clock frequency of $P1$. However, the latencies of the load, store, arithmetic, and branch instructions increase by 2, 2, 2, and 1 cycles, respectively. We call this new processor $P2$. The compiler used to generate instructions for $P2$ is the same as for $P1$. Thus, it produces the same number of instructions for program $A$. What is the CPI of application $A$ when executing on processor $P2$? Show your work.

## How to submit

Write your complete answer to `/app/answers/B.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 2

# Question B — CPI of Application A on Processor P2 (10 points)

## Solution

### Step 1: Determine P2 instruction latencies

Processor P2 has the same base design as P1, but the latencies of certain instruction types increase. Given the original P1 latencies from Part A:

| Instruction type | P1 latency | Increase | P2 latency |
|---|---:|:---:|---:|
| Load               | 10           | +2  | **12** |
| Store              | 8            | +2  | **10** |
| Arithmetic         | 4            | +2  | **6**  |
| Branch             | 4            | +1  | **5**  |

The clock frequency doubles on P2 (clock period halves), but this does **not** affect CPI directly. CPI measures cycles per instruction, not time per instruction. The doubling of clock frequency affects **execution time** (CPU time = IC × CPI / Clock Rate), but CPI itself depends only on the cycle counts and the instruction mix.

### Step 2: Confirm the instruction mix is unchanged

The problem states that the compiler used for P2 is the same as for P1, and it produces the **same number of instructions** for program A. Thus, the instruction mix remains:

| Instruction type | Fraction ($f_i$) |
|---|---:|
| Load               | 20% = 0.20 |
| Store              | 20% = 0.20 |
| Arithmetic         | 50% = 0.50 |
| Branch             | 10% = 0.10 |

### Step 3: Compute CPI for P2

CPI is the weighted average of the cycle counts of each instruction type:

$$
\begin{align*}
\text{CPI}_{P2} &= f_{\text{load}} \cdot \text{CPI}_{\text{load},\,P2}
               + f_{\text{store}} \cdot \text{CPI}_{\text{store},\,P2}
               + f_{\text{arith}} \cdot \text{CPI}_{\text{arith},\,P2}
               + f_{\text{branch}} \cdot \text{CPI}_{\text{branch},\,P2} \\[6pt]
&= 0.20 \times 12 \;+\; 0.20 \times 10 \;+\; 0.50 \times 6 \;+\; 0.10 \times 5 \\[6pt]
&= 2.40 \;+\; 2.00 \;+\; 3.00 \;+\; 0.50 \\[6pt]
&= 7.90
\end{align*}
$$

### Answer

$$
\boxed{\text{CPI} = 7.9}
$$
