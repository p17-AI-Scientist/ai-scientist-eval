# Answer to Question C

## Which processor is faster?

We compare the **average execution time per instruction** for the two processors.  Execution time per instruction is given by the product of the CPI and the clock period (the inverse of the clock frequency):

$$\text{Time per instruction} = \frac{\text{CPI}}{f}\
\text{where } f \text{ is the clock frequency.}$$

The problem states that **P2 doubles the clock frequency of P1**.  Let the clock frequency of P1 be \(f\); then the frequency of P2 is \(2f\).

From the previous answers we have:
- \(\text{CPI}_{P1} = 6.0\)
- \(\text{CPI}_{P2} = 7.9\)

### Execution time per instruction

- **P1**:
  $$T_{P1}=\frac{6.0}{f}$$
- **P2**:
  $$T_{P2}=\frac{7.9}{2f}=\frac{3.95}{f}$$

Since \(3.95 < 6.0\), the time per instruction on **P2** is smaller.  Therefore **P2 is the faster processor**.

## By how much?

The speedup (how many times faster P2 is compared to P1) is the ratio of the two execution times:

$$\text{Speedup}=\frac{T_{P1}}{T_{P2}}=\frac{6.0/f}{3.95/f}=\frac{6.0}{3.95}\approx 1.52$$

Thus P2 executes each instruction about **1.52 ×** (or **52 %**) faster than P1.

### Summary
- **Faster processor:** P2
- **Performance gain:** ≈ 1.52 × faster (≈ 52 % reduction in execution time per instruction).

*All calculations assume the same instruction count for the program, as stated, and use the CPI values derived in questions A and B.*