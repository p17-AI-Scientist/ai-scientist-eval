# Solution to Question C

## Problem Statement

We compare the execution performance of processors **P1** and **P2** for application A.

From previous parts:

| | P1 | P2 |
|:---|:---|:---|
| Average CPI | 6.0 | 7.9 |
| Clock frequency | $f$ | $2f$ (doubled) |

The instruction count $N$ and instruction mix are the same for both processors (unchanged compiler).

## Execution Time Formula

The execution time is given by:

$$T = \frac{\text{Instruction Count} \times \text{CPI}}{\text{Clock Frequency}}$$

Let $N$ be the total instruction count and $f$ be the clock frequency of P1. Then:

$$T_1 = \frac{N \times 6.0}{f}$$

$$T_2 = \frac{N \times 7.9}{2f} = \frac{3.95 \times N}{f}$$

## Comparison

We compute the **speedup** of P2 over P1:

$$\text{Speedup} = \frac{T_1}{T_2} = \frac{\displaystyle \frac{6.0N}{f}}{\displaystyle \frac{7.9N}{2f}} = \frac{6.0}{\displaystyle \frac{7.9}{2}} = \frac{6.0 \times 2}{7.9} = \frac{12.0}{7.9} = \frac{120}{79} \approx 1.52$$

Equivalently:

$$\frac{T_2}{T_1} = \frac{7.9}{12.0} = \frac{79}{120} \approx 0.658$$

## Interpretation

P2 takes approximately **65.8%** of the execution time that P1 takes, meaning P2 is approximately **1.52× faster** than P1.

**Intuition:** Although the CPI increases from 6.0 to 7.9 (about a 32% increase), the clock frequency doubles (100% increase). Since the frequency improvement (2×) more than compensates for the CPI increase (7.9/6.0 ≈ 1.32×), P2 wins.

## Answer

**P2 is faster** than P1 by a factor of $\displaystyle \frac{120}{79} \approx \boxed{1.52\times}$.
