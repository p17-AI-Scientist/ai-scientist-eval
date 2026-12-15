# Answer to Question D (Choosing the Faster Hardware Feature)

## Given data (processor **P1**)
- **Instruction latencies (cycles)**
  - Load: \(10\) cycles
  - Store: \(8\) cycles
  - Arithmetic: \(4\) cycles
  - Branch: \(4\) cycles
- **Instruction mix for application A**
  - Load: \(20\% = 0.20\)
  - Store: \(20\% = 0.20\)
  - Arithmetic: \(50\% = 0.50\)
  - Branch: \(10\% = 0.10\)
- **Original CPI** (from Question A) = \(6.0\) cycles per instruction.

## Two possible enhancements
1. **Faster branch execution unit** – branch latency reduced by a factor of 4.
2. **Faster memory device** – latency of *both* load and store instructions reduced by a factor of 2.

The goal is to minimise the CPI for the same program (same instruction count) – the lower the CPI, the faster the processor.

---

## Option 1: Faster branch unit
- New branch latency: \(4 / 4 = 1\) cycle.
- All other latencies stay the same.

CPI calculation (weighted average):
\[
\text{CPI}_{\text{branch‐fast}} =
0.20\times10 +
0.20\times8 +
0.50\times4 +
0.10\times1
= 2.0 + 1.6 + 2.0 + 0.1 = \mathbf{5.7}\ 
\]

## Option 2: Faster memory device
- New load latency: \(10 / 2 = 5\) cycles.
- New store latency: \(8 / 2 = 4\) cycles.
- Branch latency remains \(4\) cycles.

CPI calculation:
\[
\text{CPI}_{\text{memory‐fast}} =
0.20\times5 +
0.20\times4 +
0.50\times4 +
0.10\times4
= 1.0 + 0.8 + 2.0 + 0.4 = \mathbf{4.2}\
\]

---

## Comparison & Decision
| Design                | CPI | Speed‑up vs. original (\(6.0 / \text{CPI}\)) |
|-----------------------|-----|-------------------------------------------|
| Faster branch unit    | 5.7 | \(6.0 / 5.7 \approx 1.05\) (≈ 5 % faster) |
| Faster memory device   | 4.2 | \(6.0 / 4.2 \approx 1.43\) (≈ 43 % faster) |

The **memory‑device improvement yields a much lower CPI (4.2 vs. 5.7)** and therefore a larger overall speed‑up for application A.  Reducing the latency of the two most frequent operations (loads and stores together represent 40 % of the instruction mix) has a greater impact than speeding up the relatively rare branch instructions (only 10 %).

## Final choice
**Choose the faster memory device** (latency reduced by a factor of 2).  This design reduces the CPI to **4.2**, giving approximately a **1.43×** (≈ 43 %) performance improvement over the original processor P1.
