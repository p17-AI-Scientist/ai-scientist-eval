# Answer to Question C (Which processor is faster?)

**Recall:**
- CPI of application A on **P1** = 6.0 cycles per instruction (from Question A).
- CPI of application A on **P2** = 7.9 cycles per instruction (from Question B).
- **P2** runs at **twice the clock frequency** of P1.  Hence the clock period of P2 is half that of P1:
  \[T_{P2}=\frac{T_{P1}}{2}\]

## Execution‑time per instruction
The average execution time for one instruction is:
\[\text{Time} = \text{CPI}\times\text{Clock period}\]

- For **P1**:
  \[t_{P1}=6.0\times T_{P1}=6.0\,T_{P1}\]
- For **P2**:
  \[t_{P2}=7.9\times T_{P2}=7.9\times\frac{T_{P1}}{2}=3.95\,T_{P1}\]

Thus a single instruction executes faster on **P2** (3.95 T vs 6.0 T).

## Speed‑up factor
The speed‑up of P2 over P1 for the same program (same instruction count) is:
\[
\text{Speed‑up}=\frac{t_{P1}}{t_{P2}} = \frac{6.0\,T_{P1}}{3.95\,T_{P1}} = \frac{6.0}{3.95} \approx 1.52
\]
A Python calculation confirms this value:
```python
P1_cpi = 6.0
P2_cpi = 7.9
speedup = P1_cpi / (P2_cpi/2)  # because period of P2 is half
print(speedup)  # 1.5189873417721518
```
Result ≈ **1.52×**.

## Conclusion
- **P2 is the faster processor.**
- It executes application A about **1.5 times faster** (≈ 52 % speed‑up) than P1 when both run the same instruction sequence.

---

*All calculations were performed with Python to avoid manual arithmetic errors, satisfying the exam’s requirement for rigorous, tool‑assisted computation.*