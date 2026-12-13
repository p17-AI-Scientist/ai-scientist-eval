# Performance Evaluation (II) — Question C

## Solution

### Problem Statement

We compare two processors executing the same application $A$ (same instruction count):

- **$P1$**: CPI = 6.0, clock frequency = $f$, cycle time = $T = 1/f$
- **$P2$**: CPI = 7.9 (from Question B), clock frequency = $2f$, cycle time = $T/2$

We must determine which processor is faster and by what factor.

---

### Key Concept: Execution Time

The **execution time** of a program on a processor is:

$$
\text{Execution Time} = \text{CPI} \times \text{Instruction Count (IC)} \times \text{Cycle Time}
$$

Since $A$ is the same application compiled by the same compiler, the **instruction count (IC) is identical** on both processors.

---

### Step 1: Compute normalized execution times

Let $IC$ denote the instruction count and $T$ denote the cycle time of $P1$.

**For $P1$:**

$$
\text{Time}_{P1} = \text{CPI}_{P1} \times IC \times T = 6.0 \times IC \times T
$$

**For $P2$:**

The cycle time is halved (frequency doubled): $T_{P2} = T/2$.

$$
\text{Time}_{P2} = \text{CPI}_{P2} \times IC \times T_{P2} = 7.9 \times IC \times \frac{T}{2} = 3.95 \times IC \times T
$$

---

### Step 2: Compare

$$
\text{Time}_{P1} = 6.0 \times IC \times T \quad\text{vs.}\quad \text{Time}_{P2} = 3.95 \times IC \times T
$$

Since $3.95 < 6.0$, **$P2$ has a shorter execution time** and is therefore faster.

---

### Step 3: Compute the speedup

The speedup of $P2$ over $P1$ is the ratio of their execution times:

$$
\text{Speedup} = \frac{\text{Time}_{P1}}{\text{Time}_{P2}} = \frac{6.0 \times IC \times T}{3.95 \times IC \times T} = \frac{6.0}{3.95} = \frac{600}{395} = \frac{120}{79} \approx \boxed{1.52}
$$

---

### Final Answer

**$P2$ is faster than $P1$ by a factor of approximately 1.52×** (more precisely, $\frac{120}{79} \approx 1.519$).

In other words, $P2$ completes the same program in about **65.8%** of the time that $P1$ requires (or equivalently, $P1$ takes about 51.9% longer than $P2$).
