# Answer to Question D (Performance Evaluation)

**Processor P1 latency (cycles per instruction type)**
- Load: 10 cycles
- Store: 8 cycles
- Arithmetic: 4 cycles
- Branch: 4 cycles

**Application A instruction mix**
- Load  20 % (0.20)
- Store  20 % (0.20)
- Arithmetic 50 % (0.50)
- Branch  10 % (0.10)

The original average CPI for the application was already computed in part A as

\[\text{CPI}_{\text{orig}} = 0.20\times10 + 0.20\times8 + 0.50\times4 + 0.10\times4 = 6.0 \text{ cycles/instruction}\]

We have two possible enhancements:

1. **Faster branch execution unit** – branch latency is reduced by a factor of 4.
2. **Faster memory device** – latencies of *both* load and store instructions are reduced by a factor of 2.

All other latencies remain unchanged.

---

## 1. Faster branch unit

Branch latency becomes \(4/4 = 1\) cycle.

```python
load = 10
store = 8
arith = 4
branch = 4
freq = {'load':0.2,'store':0.2,'arith':0.5,'branch':0.1}
CPI_branch = freq['load']*load + freq['store']*store + freq['arith']*arith + freq['branch']*(branch/4)
print(CPI_branch)
```

Result (computed with Python 3): **5.70 cycles per instruction**.

Speedup relative to the original design:
\[\text{Speedup}_{\text{branch}} = \frac{6.0}{5.70} \approx 1.05\] – about a **5 %** improvement.

---

## 2. Faster memory device

Load latency becomes \(10/2 = 5\) cycles, store latency becomes \(8/2 = 4\) cycles.

```python
CPI_mem = freq['load']*(load/2) + freq['store']*(store/2) + freq['arith']*arith + freq['branch']*branch
print(CPI_mem)
```

Result (computed with Python 3): **4.20 cycles per instruction**.

Speedup relative to the original design:
\[\text{Speedup}_{\text{mem}} = \frac{6.0}{4.20} \approx 1.43\] – about a **43 %** improvement.

---

## Decision

Comparing the two options, the **faster memory device** yields a substantially lower CPI (4.20 vs. 5.70) and a much larger overall speedup (≈ 1.43× vs. ≈ 1.05×). Therefore, the optimal design choice is to **use the extra area for the faster memory device**.

---

*All numeric calculations were performed with Python 3 to avoid manual arithmetic errors.*