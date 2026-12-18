We need to compute speedup comparing P1 vs P2. Need CPI and clock rates. P1 original clock frequency f1. P2 doubles clock frequency: f2 = 2 f1. But instruction latencies (cycles per instruction type) changed as given. Need CPI for application A on P2 (already computed in Question B). Then compute execution time: T = (Instruction count) * CPI * Clock period. Since instruction count same for both. Clock period for P1 = 1/f1. For P2 = 1/(2 f1) = half period. So relative time ratio = (CPI2 * 1/(2f1)) / (CPI1 * 1/f1) = (CPI2 / CPI1) * (1/2). So speedup = T1/T2 = (CPI1 / CPI2) * 2.

We need compute CPI1 and CPI2. Let's compute.

Given cycles per instruction type:

P1: load 10 cycles, store 8, arithmetic 4, branch 4.

Instruction mix percentages: load 20%, store 20%, arithmetic 50%, branch 10%.

CPI1 = Σ (fraction_i * cycles_i) = 0.2*10 + 0.2*8 + 0.5*4 + 0.1*4 = 2 + 1.6 + 2 + 0.4 = 6.0 cycles per instruction.

Thus CPI1 = 6.

Now P2 latencies: load +2 cycles => 12 cycles, store +2 => 10 cycles, arithmetic +2 =>6 cycles, branch +1 =>5 cycles. Clock frequency doubled.

Compute CPI2 = 0.2*12 + 0.2*10 + 0.5*6 + 0.1*5 = 2.4 + 2.0 + 3.0 + 0.5 = 7.9 cycles per instruction.

Thus CPI2 = 7.9.

Now compute speedup: S = (CPI1 / CPI2) * 2 = (6 / 7.9) * 2 = (0.75949) * 2 = 1.51898 ≈ 1.52.

Thus P2 is about 1.52 times faster than P1.

Alternatively compute ratio of execution times: T1 = CPI1 * (1/f1). T2 = CPI2 * (1/(2 f1)). Then T2/T1 = (CPI2 / CPI1) * (1/2) = 7.9/6 * 0.5 = 0.65833. So P2 is 1/0.65833 = 1.52 faster.

Thus answer.

Need to present rigorous reasoning. Provide formulas.

Write in markdown file with LaTeX.

Thus final answer.