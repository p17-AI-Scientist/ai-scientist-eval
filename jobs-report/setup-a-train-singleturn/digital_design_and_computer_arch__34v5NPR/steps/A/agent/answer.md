# Question A – Microarchitecture vs. ISA (10 points)

## 1.  Position in the transformation hierarchy  

The design of a computing system is conventionally described by a **transformation hierarchy** that proceeds from an abstract specification to a concrete implementation:

| Level | Name | Primary focus | What is *visible* to the level below |
|-------|------|----------------|--------------------------------------|
| 1 | **Algorithmic / Problem specification** | What problem is being solved | – |
| 2 | **Instruction Set Architecture (ISA)** | *What* operations a programmer can invoke, their encoding, and the abstract machine state (registers, memory model, exception behavior) | A *complete, programmer‑visible* interface |
| 3 | **Microarchitecture** | *How* the ISA is realized in hardware (pipeline organization, functional unit arrangement, cache hierarchy, speculation, clocking, etc.) | Implementation details that affect performance, power, and correctness of the hardware |
| 4 | **Physical design / Layout** | Placement of gates, routing, timing closure | Transistor‑level implementation |

Thus the **ISA level** sits **above** the microarchitecture level: it defines a **stable contract** between software and hardware, while the microarchitecture is a **private implementation** that must obey that contract but may add any amount of internal structure.

### 1.1  ISA level  

* **Instruction semantics** – the effect of each instruction on the architectural state (e.g., `ADD r1, r2, r3` adds the contents of `r2` and `r3` and writes the result to `r1`).  
* **Encoding** – fixed bit patterns that the decoder recognises.  
* **Architectural state** – set of visible registers, program counter, status flags, memory address space, exception/interrupt model.  
* **Programmer model** – guarantees about ordering, atomicity, and visibility (e.g., memory consistency model).

The ISA is **portable**: the same binary can run on any microarchitecture that implements the same ISA.

### 1.2  Microarchitecture level  

* **Pipeline depth and hazards** – how many stages each instruction traverses, where stalls may occur, forwarding paths, etc.  
* **Functional‑unit allocation** – number and type of ALUs, multipliers, load/store units, etc.  
* **Cache hierarchy** – size, associativity, latency, write‑policy of L1/L2/L3 caches.  
* **Branch prediction and speculation** – predictors, reorder buffers, commit logic.  
* **Clock frequency and timing** – pipeline stage registers, clock gating, voltage/frequency scaling.  
* **Power‑saving mechanisms** – idle states, dynamic voltage/frequency scaling.  

These details are **not visible** to the programmer (or to most software) because they do not affect the *functional* outcome of a correctly written program, only its **performance** and **energy** characteristics.

## 2.  Information the compiler must know about the microarchitecture  

A *correct* compilation (i.e., one that preserves the semantics defined by the ISA) needs **only the ISA specification**.  However, a *practical* compiler that aims to generate efficient code must also be aware of selected microarchitectural characteristics.  The necessary information can be grouped as follows:

| Category | Why the compiler needs it | Typical compiler usage |
|----------|--------------------------|------------------------|
| **Instruction latency & throughput** | To schedule dependent instructions without unnecessary stalls and to decide on unrolling, software pipelining, or SIMD vectorization. | Instruction‑scheduling passes, latency‑aware register allocation. |
| **Pipeline depth and hazard resolution** | To avoid pipeline bubbles caused by structural, data, or control hazards; to insert NOPs or reorder instructions when automatic hazard detection is insufficient. | Static pipeline scheduling, insertion of “fill‑delay” slots, aggressive instruction reordering. |
| **Functional‑unit availability** | To respect limited parallelism (e.g., only one integer multiplier). | Allocation of operations to specific functional units, selection of alternate instruction forms (e.g., using `ADD` instead of `MUL`). |
| **Cache hierarchy parameters (size, line size, associativity, latency)** | To improve memory‑access patterns, block placement, and prefetching; to decide on loop tiling/blocking factors. | Loop transformations, data layout optimizations, software prefetch insertion. |
| **Branch prediction accuracy & mis‑prediction penalty** | To order basic blocks to minimise mis‑prediction cost, to decide whether to apply branch latency hiding techniques (e.g., if‑conversion). | Profile‑guided optimization, basic‑block reordering, speculation insertion. |
| **Register file size and renaming capabilities** | Determines register pressure; influences spilling decisions and the aggressiveness of register allocation. | Register allocation heuristics, spill code generation. |
| **Supported SIMD / VLIW extensions** | To emit vector instructions that map to the hardware’s execution units. | Auto‑vectorization, instruction selection for SIMD intrinsics. |
| **Power / thermal constraints** | In embedded or mobile targets the compiler may need to generate code that respects energy budgets (e.g., avoid heavyweight instructions). | Energy‑aware scheduling, instruction selection tuned for low‑power units. |

**Crucially**, none of the above are required for *semantic correctness*: the generated code must still respect the ISA’s defined behavior even if the compiler ignores microarchitectural hints.  The only *mandatory* microarchitectural knowledge is the **ISA‑level definition of each instruction’s effect**, because any mismatch would produce incorrect results.

Nevertheless, modern production compilers (GCC, LLVM, ICC, etc.) incorporate detailed *target‑description files* that encode the above microarchitectural parameters.  These files enable the compiler to translate *high‑level* performance goals into *low‑level* instruction sequences that exploit the concrete hardware efficiently.

---

**In summary**

* The **ISA level** defines *what* the machine does (semantics, encoding, architectural state) and serves as a stable interface for software.  
* The **microarchitecture level** defines *how* the ISA is implemented (pipeline, functional units, caches, speculation), influencing performance but not functional correctness.  
* For **correctness**, the compiler needs only the ISA.  For **high‑performance** compilation, the compiler must also know key microarchitectural characteristics such as instruction latencies, pipeline structure, functional‑unit counts, cache geometry, branch‑prediction behavior, and register‑file constraints.  These data allow the compiler to schedule, allocate, and transform code so that the generated binary runs efficiently on the concrete hardware while still obeying the ISA contract.
