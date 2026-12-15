# Solution to Question B

## Problem Statement

Processor **P1** latencies:

| Instruction type | CPI on P1 |
|:---|:---|
| Load  | 10 |
| Store |  8 |
| Arithmetic | 4 |
| Branch | 4 |

Processor **P2** is a new design with **doubled clock frequency**. The instruction latencies increase by:

| Instruction type | Increase |
|:---|:---|
| Load  | +2 cycles |
| Store | +2 cycles |
| Arithmetic | +2 cycles |
| Branch | +1 cycle |

The compiler is unchanged, so the **instruction count and instruction mix remain the same**:

| Instruction type | Fraction |
|:---|:---|
| Load    | 20% (0.20) |
| Store   | 20% (0.20) |
| Arithmetic | 50% (0.50) |
| Branch  | 10% (0.10) |

We are asked to compute the **average CPI** of application A on processor P2.

## Step 1: Determine P2 Latencies

The CPI for each instruction type on P2 is P1's CPI plus the given increase:

- **Load:** $10 + 2 = 12$ cycles
- **Store:** $8 + 2 = 10$ cycles
- **Arithmetic:** $4 + 2 = 6$ cycles
- **Branch:** $4 + 1 = 5$ cycles

| Instruction type | CPI on P2 |
|:---|:---|
| Load  | 12 |
| Store | 10 |
| Arithmetic | 6 |
| Branch | 5 |

**Note on clock frequency:** P2's clock frequency is doubled relative to P1. This means each *cycle* is half as long in wall-clock time. However, **CPI measures cycles per instruction**, which depends only on the number of cycles per instruction, not on the clock period. Therefore, the frequency doubling does **not** directly affect the CPI value — it would affect *execution time* (via the formula $\text{Execution Time} = \frac{\text{Instruction Count} \times \text{CPI}}{\text{Clock Frequency}}$), but the question asks only for CPI.

## Step 2: Compute Weighted Average CPI

Using the formula $\text{CPI}_\text{avg} = \sum_i f_i \cdot \text{CPI}_i$:

- **Load:** $f_\text{load} \cdot \text{CPI}_\text{load} = 0.20 \times 12 = 2.4$
- **Store:** $f_\text{store} \cdot \text{CPI}_\text{store} = 0.20 \times 10 = 2.0$
- **Arithmetic:** $f_\text{arith} \cdot \text{CPI}_\text{arith} = 0.50 \times 6 = 3.0$
- **Branch:** $f_\text{branch} \cdot \text{CPI}_\text{branch} = 0.10 \times 5 = 0.5$

Summing all contributions:

$$\text{CPI}_\text{avg} = 2.4 + 2.0 + 3.0 + 0.5 = 7.9$$

## Verification

- Fractions sum to 1.0: $0.20 + 0.20 + 0.50 + 0.10 = 1.00$. ✓
- CPI of 7.9 lies between the minimum per-instruction CPI on P2 (5) and the maximum (12). ✓

## Answer

$$\boxed{\text{CPI}_\text{avg} = 7.9}$$
