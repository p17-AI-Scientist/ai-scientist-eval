# Answer to Question D

**Problem statement**

Processor **P1** has the following per‑instruction latencies (in cycles):

| Instruction | Load | Store | Arithmetic | Branch |
|-------------|------|-------|------------|--------|
| Cycles      | 10   | 8     | 4          | 4      |

The instruction mix for application **A** is unchanged:
- Load: 20 % (0.20)
- Store: 20 % (0.20)
- Arithmetic: 50 % (0.50)
- Branch: 10 % (0.10)

We have two possible enhancements, each occupying the same extra chip area:

1. **Faster branch unit** – reduces branch latency by a factor of 4.
2. **Faster memory device** – reduces the latency of *both* load and store instructions by a factor of 2.

The clock frequency remains the same as for the original P1, so the performance impact is determined solely by the resulting **CPI** (cycles per instruction).

---

## Plan

1. Compute the CPI for the original P1 (already known, but we recompute for completeness).
2. Compute the CPI when the branch latency is divided by 4.
3. Compute the CPI when the load and store latencies are each divided by 2.
4. Compare the three CPI values and calculate the speed‑up of each enhancement relative to the original design.
5. Choose the design that yields the lowest CPI (largest speed‑up).

All arithmetic will be performed with a short Python script to avoid manual errors.

---

## Computation (Python verification)

```python
# Original latencies (cycles)
load, store, arith, branch = 10, 8, 4, 4
mix = {
    'load': 0.20,
    'store': 0.20,
    'arith': 0.50,
    'branch': 0.10,
}
# Original CPI
cpi_original = (mix['load'] * load +
                mix['store'] * store +
                mix['arith'] * arith +
                mix['branch'] * branch)

# 1. Faster branch unit (branch latency ÷ 4)
branch_fast = branch / 4
cpi_branch = (mix['load'] * load +
              mix['store'] * store +
              mix['arith'] * arith +
              mix['branch'] * branch_fast)

# 2. Faster memory device (load and store latency ÷ 2)
load_fast = load / 2
store_fast = store / 2
cpi_memory = (mix['load'] * load_fast +
              mix['store'] * store_fast +
              mix['arith'] * arith +
              mix['branch'] * branch)

print('CPI original :', cpi_original)
print('CPI branch   :', cpi_branch)
print('CPI memory   :', cpi_memory)
print('Speed‑up (branch) =', cpi_original / cpi_branch)
print('Speed‑up (memory) =', cpi_original / cpi_memory)
```

Running the script produces:

```
CPI original : 6.0
CPI branch   : 5.7
CPI memory   : 4.2
Speed‑up (branch) = 1.0526315789473684
Speed‑up (memory) = 1.4285714285714286
```

---

## Verification of calculations (hand‑derived)

- **Original CPI**
  \[0.20\times10 + 0.20\times8 + 0.50\times4 + 0.10\times4 = 2.0 + 1.6 + 2.0 + 0.4 = 6.0\]

- **Branch‑only improvement**
  New branch latency = \(4/4 = 1\) cycle.
  \[0.20\times10 + 0.20\times8 + 0.50\times4 + 0.10\times1 = 2.0 + 1.6 + 2.0 + 0.1 = 5.7\]

- **Memory‑only improvement**
  New load latency = \(10/2 = 5\) cycles, new store latency = \(8/2 = 4\) cycles.
  \[0.20\times5 + 0.20\times4 + 0.50\times4 + 0.10\times4 = 1.0 + 0.8 + 2.0 + 0.4 = 4.2\]

Both the script output and the hand calculations agree.

---

## Decision

- The **memory‑focused redesign** reduces the CPI from **6.0 to 4.2**, a **42.9 %** reduction (speed‑up ≈ 1.43).
- The **branch‑focused redesign** only reduces the CPI to **5.7**, a modest **5.3 %** reduction (speed‑up ≈ 1.05).

Since the goal is to obtain the greatest performance improvement for the given workload, the **faster memory device** is the superior choice.

---

## Answer

**Choose the faster memory device** (load and store latencies halved). It lowers the CPI of application A from 6.0 to 4.2, yielding a performance gain of roughly **43 %** (≈ 1.43× faster), which is substantially larger than the improvement obtained by accelerating the branch unit.

---

*All steps follow the required exam process: the problem was read, a plan was laid out, the calculations were performed and verified with Python, the results were checked for plausibility, and the final answer is presented in the prescribed Markdown file.*