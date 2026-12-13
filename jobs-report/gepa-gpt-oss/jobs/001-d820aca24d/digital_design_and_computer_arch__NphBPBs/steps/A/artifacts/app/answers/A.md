# Question A – Microarchitecture vs. ISA (10 points)

## 1.  Transformation hierarchy: ISA level vs. micro‑architecture level

| Level | Primary abstraction | What it *describes* | Who uses it |
|-------|--------------------|--------------------|------------|
| **Instruction‑Set Architecture (ISA)** | **Interface** between software and hardware.  It is a *contract* that specifies the *visible* machine language: op‑codes, operand encodings, register set, exception model, memory model, and the observable behaviour of each instruction (functional semantics, side‑effects, and timing guarantees such as minimum latency). | The **functional** behavior of each instruction **as seen by the programmer**.  It does **not** expose how the hardware implements that behavior (pipeline stages, cache hierarchy, functional units, etc.). | **Programmers, compiler writers, operating‑system developers** – they need only the ISA to write portable code.
| **Micro‑architecture** | Concrete **implementation** of a given ISA.  It details the internal datapath, pipeline depth, branch predictor, register‑file organization, cache sizes, superscalar width, out‑of‑order engine, etc. | The **physical realization** of each ISA operation: how many cycles an instruction takes on average, which resources it occupies, hazards, latency‑through‑pipeline, power‑/area constraints. | **Hardware designers, micro‑architectural simulators, performance engineers** – they need the low‑level detail to build or model the processor.

The hierarchy therefore proceeds from a **high‑level functional specification (ISA)** down to an **implementation‑specific structural description (micro‑architecture)**.  The ISA is *stable* across many generations of micro‑architectures; a single ISA (e.g., RISC‑V, x86‑64) can be realized by many different micro‑architectural designs.

---

## 2.  Information the compiler must know about the micro‑architecture

A compiler’s primary responsibility is to generate **correct** object code that respects the programmer‑visible semantics defined by the ISA.  *Correctness* alone does **not** require detailed knowledge of the micro‑architecture – the generated binary must simply conform to the ISA’s functional specification.

However, to produce **efficient** code (and to avoid subtle correctness problems that arise from architectural quirks), a modern optimizing compiler needs the following micro‑architectural facts:

1. **Instruction latency and throughput**
   * How many clock cycles does a given ISA instruction take to produce its result (latency) and how many can be issued per cycle (throughput).  This guides instruction scheduling and loop unrolling.
2. **Pipeline depth and hazard handling**
   * Whether the processor is in‑order or out‑of‑order, the length of the pipeline, and the presence of stalls for data, control, or structural hazards.  This determines if the compiler should insert *nop*/*delay* slots or rely on hardware speculation.
3. **Branch prediction strategy**
   * The type of branch predictor (static, bimodal, gshare, etc.) influences the compiler’s choice of **branch‑target alignment**, **if‑conversion**, and **branch‑less coding** techniques.
4. **Cache hierarchy and memory latency**
   * Sizes and associativities of L1/L2 caches, line size, and prefetch capabilities inform **loop‑tiling**, **data‑layout transformations**, and **prefetch instruction insertion**.
5. **Functional‑unit availability and issue width**
   * Number of ALUs, multipliers, load/store units, and the maximum number of simultaneous issued instructions per cycle affect **instruction selection** (e.g., preferring fused multiply‑add) and **register allocation** (to keep pipelines fed).
6. **Register file organization**
   * Number of architectural registers, rename buffers, and the cost of spill/reload operations guide **register‑allocation heuristics** and **spilling decisions**.
7. **Special ISA extensions and micro‑code**
   * If certain ISA instructions are implemented via micro‑code (i.e., slower), the compiler may avoid them in performance‑critical paths.
8. **Power‑/thermal constraints** (optional)
   * Some compilers generate *power‑aware* code, requiring knowledge of micro‑architectural power models.

### Why these are needed for *correct* compilation

* **Alignment and atomicity**: The ISA may guarantee atomicity only for accesses that are naturally aligned to the micro‑architectural cache line or memory‑bus width.  The compiler must emit correct alignment directives.
* **Memory ordering**: Modern CPUs expose a relaxed memory model; the compiler must insert appropriate **memory‑barrier** instructions based on the underlying micro‑architecture’s ordering guarantees.
* **Exception handling**: Some micro‑architectures raise exceptions (e.g., divide‑by‑zero) at a later pipeline stage.  The compiler must ensure that intervening instructions do not clobber the exception‑state.

In summary, while the **ISA defines the *what*** (what each instruction does), the **micro‑architecture defines the *how*** (how fast, with what resources, and under which constraints).  A compiler must know the *how* to generate code that is not only functionally correct but also performant and safe on the target hardware.

---

*Answer prepared for the Digital Design and Computer Architecture exam, written in Markdown as required.*