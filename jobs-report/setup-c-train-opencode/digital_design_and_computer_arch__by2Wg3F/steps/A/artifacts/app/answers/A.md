# Question A – Microarchitecture vs. ISA (10 points)

**Microarchitecture level**
- Also called the *implementation* level of a processor.
- Describes **how** a given Instruction‑Set Architecture (ISA) is realized in hardware.
- Concerns datapaths, pipelines, functional units, branch predictors, caches, clocking, power‑gating, micro‑coded control, register renaming, out‑of‑order execution, etc.
- It is concerned with performance, power, area, timing, and the concrete physical resources that execute the ISA instructions.

**ISA (Instruction‑Set Architecture) level**
- The *architectural* interface that a programmer (or compiler) sees.
- Specifies the set of machine instructions, their encoding, the programmer‑visible registers, the memory model, exception/interrupt semantics, and the abstract behavior of each instruction (what result it produces, not how).
- Provides binary compatibility: a program compiled for a given ISA can run on any micro‑architecture that implements that ISA.

**Relationship in the transformation hierarchy**
1. **Algorithm → Language → Compiler → ISA** – The compiler translates high‑level language constructs into a sequence of ISA instructions, respecting the *programmer‑visible* semantics.
2. **ISA → Microarchitecture → Circuit → Transistor** – The microarchitecture implements those ISA operations, turning each instruction into a series of internal micro‑operations (μops) that drive the hardware.

Thus the ISA is an abstraction layer that hides the details of the microarchitecture, while the microarchitecture is a concrete realization of that abstraction.

---

## Information the compiler needs about the microarchitecture
Although the ISA defines the *legal* instructions, a compiler must also be aware of several micro‑architectural characteristics to generate efficient and correct code:

1. **Instruction latency and throughput**
   - Number of cycles each ISA instruction (or micro‑op) takes to execute.
   - Whether multiple instances of an instruction can be issued in the same clock (issue width).
   - This guides instruction scheduling and loop unrolling.

2. **Pipeline depth and hazards**
   - Length of the pipeline, presence of forwarding paths, and stalls caused by data, control, or structural hazards.
   - Enables the compiler to insert NOPs, reorder instructions, or apply software pipelining.

3. **Register set and calling convention**
   - Number of physical registers, whether they are architecturally visible or only internal (e.g., renaming registers).
   - Influences register allocation and spill code generation.

4. **Cache hierarchy and memory latency**
   - Sizes, line sizes, associativity, and miss penalties for L1/L2/L3 caches.
   - Allows the compiler to perform loop tiling, prefetch insertion, and data‑layout transformations.

5. **Branch prediction strategy**
   - Type of predictor (static, bimodal, gshare, etc.) and its accuracy.
   - Affects placement of conditional code, branch‑less equivalents, and placement of hot/cold blocks.

6. **Supported micro‑coding / instruction extensions**
   - Presence of SIMD/vector extensions, fused‑multiply‑add, atomic primitives, etc.
   - Determines which ISA sub‑set the compiler can exploit for performance.

7. **Alignment and addressing restrictions**
   - Required alignment for loads/stores, maximum immediate sizes, and page‑fault handling.
   - Guides the generation of data structures and address calculations.

8. **Power‑/thermal constraints (optional)**
   - Some compilers target low‑power microarchitectures and must avoid aggressive unrolling or high‑frequency instruction mixes.

**Why these are needed for correctness**
- **Correctness** (not just performance) can be affected by micro‑architectural details such as *memory ordering* guarantees, atomicity of certain instructions, and *pipeline side‑effects* (e.g., shadow‑stack handling of exceptions). The compiler must emit the proper barrier/serializing instructions when the ISA’s memory model together with the micro‑architecture demands them.
- **Undefined‑behavior avoidance**: If the compiler assumes a latency that is shorter than the actual hardware, it may schedule dependent instructions too early, causing hazards that the hardware cannot resolve, leading to incorrect results on in‑order pipelines without sufficient forwarding.

In summary, while the ISA defines *what* a program may do, the compiler must be aware of *how* the target microarchitecture executes those ISA operations in order to produce code that is both correct on that hardware and as efficient as possible.
