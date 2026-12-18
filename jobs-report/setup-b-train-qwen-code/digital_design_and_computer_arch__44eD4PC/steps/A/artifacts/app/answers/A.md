# Question A – Microarchitecture vs. ISA (10 points)

**Microarchitecture level**
- Also called the *implementation* or *micro‑level* of the transformation hierarchy.
- Describes **how** a particular instruction set architecture (ISA) is realized inside a concrete processor.
- Includes details such as:
  - Pipeline depth, stage boundaries and forwarding logic
  - Functional‑unit organization (ALU, multiplier, load‑store units, branch predictor, etc.)
  - Micro‑coded vs. hard‑wired control, datapath width, register file size, cache hierarchy, out‑of‑order engine, speculation mechanisms, clock frequency, power‑gating, etc.
- These are *implementation‑specific* and may differ wildly between chips that expose the **same ISA**.

**ISA level**
- The *Instruction Set Architecture* is the abstract machine visible to software.
- It defines the **what**: the programmer’s view of the machine – the binary instruction encoding, the registers, the addressing modes, the execution semantics of each instruction, the exception model, and the system‑call/privilege interface.
- The ISA is intentionally **stable**: a program compiled for a given ISA can run on any microarchitecture that implements that ISA, regardless of internal differences.

---

## Compiler knowledge of the microarchitecture

A compiler’s primary responsibility is to translate a high‑level program into a **correct** sequence of ISA instructions.  Correctness only depends on the **behaviour** defined by the ISA, not on the underlying microarchitecture.  Nevertheless, to generate **efficient** code the compiler must be aware of certain microarchitectural characteristics:

1. **Instruction latency and throughput** – how many cycles an instruction takes to produce a result and how many such instructions can be issued per cycle.  This guides scheduling (e.g., instruction reordering, software pipelining) and selection of alternative instruction sequences.
2. **Pipeline structure** – depth, presence of branch prediction, and hazard detection dictate how the compiler should place branch delay slots, insert NOPs, or perform branch‑target alignment.
3. **Functional‑unit availability** – number and type of execution units (e.g., integer ALU, FPU, SIMD units).  The compiler performs **register‑allocation** and **instruction‑selection** that respects resource constraints to avoid structural stalls.
4. **Cache hierarchy and memory‑system parameters** – line size, associativity, latency, and prefetch behaviour influence loop‑tiling, data‑layout decisions, and placement of memory‑access instructions.
5. **Micro‑op fusion / macro‑op support** – some microarchitectures combine certain instruction pairs into a single micro‑op; the compiler can exploit this by emitting the fused pattern.
6. **Branch predictor characteristics** – knowledge of predictor type (e.g., Bimodal, Gshare) can affect the cost model used for conditional branches and therefore the aggressiveness of branch‑prediction‑friendly transformations.
7. **Alignment and padding rules** – requirements for instruction or data alignment that affect code size and cache‑line utilisation.
8. **Special extensions** – SIMD extensions (AVX, NEON), vector length, and dedicated instructions that exist only on particular microarchitectures.

The compiler treats the above as **performance‑related** information; it does **not** need to know the exact transistor layout, clock‑tree, or power‑gating policy to preserve functional correctness.  Therefore, the minimal set required for *correct* compilation is the ISA definition itself, while the listed microarchitectural details are required for *optimising* the generated binary.

---

**Summary** – The microarchitecture specifies *how* an ISA is implemented (pipeline, resources, timing), whereas the ISA specifies *what* the programmer sees (instruction semantics).  For functional correctness the compiler only needs the ISA; to produce high‑performance code it must also know latency, resource limits, cache behaviour, and other microarchitectural attributes of the target processor.
