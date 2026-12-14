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

# Answer to Question A

The performance metric **MIPS** (Millions of Instructions per Second) can be derived directly from the processor’s **IPC** (instructions per cycle) and its clock frequency.

The relationship is:

```
MIPS = IPC × Clock Frequency (in MHz)
```

For the processor implementing ISA **A** we are given:
- IPC = **10** instructions per cycle
- Clock frequency = **500 MHz**

Applying the formula:

```
MIPS = 10 × 500 = 5000
```

Hence, the processor implementing ISA **A** achieves **5,000 MIPS**.

---
*All calculations were performed using the exact values provided; no additional assumptions were introduced.*

## Earlier part 2

## Question B (10 points)

What is the performance in MIPS of the processor implementing ISA $B$?

## How to submit

Write your complete answer to `/app/answers/B.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 2

# Answer to Question B

The performance metric **MIPS** (Millions of Instructions per Second) can be derived from the processor’s **IPC** (instructions per cycle) and its clock frequency using the relationship:

```
MIPS = IPC \times \text{Clock Frequency (in MHz)}
```

For the processor implementing ISA **B** we are given:
- IPC = **2** instructions per cycle
- Clock frequency = **600 MHz**

Applying the formula:

```
MIPS = 2 \times 600 = 1200
```

Thus, the processor implementing ISA **B** achieves **1,200 MIPS**.

*All calculations were performed directly from the supplied values; no additional assumptions were introduced.*
