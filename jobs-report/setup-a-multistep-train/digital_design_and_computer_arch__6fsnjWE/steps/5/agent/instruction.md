You are taking a written university "Digital Design and Computer Architecture" exam.

# Topic: Microarchitecture vs. ISA (II) (10 points)

## Problem context

A new CPU has two comprehensive user manuals available for purchase as shown in Table 1.

| Manual Title | Cost | Description |
| :--- | :--- | :--- |
| the_isa.pdf | CHF 1 million | describes the ISA in detail |
| the_microarchitecture.pdf | CHF 10 million | describes the microarchitecture in detail |

Table 1: Manual Costs

Unfortunately, the manuals are extremely expensive, and you can only afford one of the two. If both manuals might be useful, you would prefer the cheaper one.

## Question 5 (10 points)

For each of the following questions that you would like to answer, decide which manual is more likely to help. Note: we will subtract 1 point for each incorrect answer.

### Items

1) The latency of a branch predictor misprediction.
2) The size of a physical memory page.
3) The memory-mapped locations of exception vectors.
4) The function of each bit in a programmable branch-predictor configuration register.
5) The bit-width of the interface between the CPU and the L1 cache.
6) The number of pipeline stages in the CPU.
7) The order in which loads and stores are executed by a multi-core CPU.
8) The memory addressing modes available for arithmetic operations.
9) The program counter width.
10) The number of cache sets at each level of the cache hierarchy.

## How to submit

For each item, choose one of: the_isa.pdf, the_microarchitecture.pdf. A correct answer gives 1 point, a wrong one -1 points, and a blank one 0 points; the total is at least 0 points.

Write your answers to `/app/answers/5.json` as a JSON object that maps each item label to the choice you pick, in this shape (leave an item out to leave it blank):

```json
{"answers": {"<label>": "<choice>"}}
```

Only this file is graded.
