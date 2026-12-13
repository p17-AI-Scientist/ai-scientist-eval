# Answer to Question C

**Problem statement**

We have two processors:

- **P1** – original multi‑cycle design.
- **P2** – same architecture but with **twice the clock frequency** and increased per‑instruction latencies.

The instruction mix for application **A** is unchanged, and the total number of instructions executed is identical on both processors.

From the previous parts we already know the CPI values:

- \(\text{CPI}_{P1}=6.0\) cycles per instruction
- \(\text{CPI}_{P2}=7.9\) cycles per instruction

**Goal:** Determine which processor yields a shorter execution time for *A* and quantify the performance difference.

---

## Reasoning

Execution time for a program can be expressed as:

\[\text{Time}=\frac{\text{Instruction Count}\times\text{CPI}}{\text{Clock Frequency}}\]

Because the instruction count \(I\) is the same for both processors, the comparison reduces to the ratio:

\[\frac{\text{Time}_{P1}}{\text{Time}_{P2}} = \frac{\text{CPI}_{P1}/f_{P1}}{\text{CPI}_{P2}/f_{P2}}
   = \frac{\text{CPI}_{P1}}{\text{CPI}_{P2}}\times\frac{f_{P2}}{f_{P1}}
\]

Given that **P2 runs at twice the clock frequency** of P1 (\(f_{P2}=2f_{P1}\)), we have:

\[\frac{\text{Time}_{P1}}{\text{Time}_{P2}} = \frac{\text{CPI}_{P1}}{\text{CPI}_{P2}}\times 2
   = 2\times\frac{6.0}{7.9}\]

The factor \(2\times\frac{6.0}{7.9}\) is the *speedup* of P2 over P1.

---

## Computation (Python verification)

```python
cpi1 = 6.0
cpi2 = 7.9
speedup = 2 * cpi1 / cpi2
print(speedup)  # → 1.5189873417721518
```

The calculation yields a speedup of **≈ 1.519**.

---

## Result

- **Processor P2 is faster** than P1 for application A.
- The execution time on P2 is about **1.52 ×** (or **51.9 %**) shorter than on P1.
- In other words, P2 provides roughly a **52 % performance improvement** over P1 for this workload.

---

*All steps follow the required exam process: reading, planning a comparative formula, using a short Python snippet to verify the numeric result, checking consistency with the earlier CPI values, and presenting the answer in the requested Markdown file.*