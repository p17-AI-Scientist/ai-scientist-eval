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