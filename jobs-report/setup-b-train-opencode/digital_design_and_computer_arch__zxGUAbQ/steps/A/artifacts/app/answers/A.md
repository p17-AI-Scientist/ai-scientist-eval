# Question A (10 points)

## Microarchitecture vs. ISA in the Transformation Hierarchy

The **instruction‑set architecture (ISA)** is the abstract interface between software (programs, compilers, operating systems) and hardware.  It defines *what* operations a processor can perform and *how* they are encoded, but it does **not** prescribe *how* those operations are implemented internally.  An ISA specification typically includes:
- The set of instructions (mnemonics, op‑codes).
- Operand types (register, immediate, memory addressing modes).
- Behavioural semantics (the effect on architectural state: registers, program counter, flags, memory).
- Visibility of architectural state to software (e.g., which registers are programmer‑visible, which status flags are defined).
- Exception and interrupt handling model.

The **microarchitecture** (or implementation level) is a concrete realization of a given ISA.  It describes *how* the processor actually executes each ISA instruction.  Microarchitectural details include:
- Pipeline depth, stages, and hazards handling.
- Functional‑unit organization (ALUs, multiplier, load/store units, branch predictor, caching hierarchy).
- Register‑file organization (size, renaming, forwarding).
- Timing information (latency, throughput, clock‑cycle count for each operation).
- Physical resources such as caches, buffers, and interconnects.
- Power‑management and clock‑gating schemes.

Thus, the transformation hierarchy can be viewed as:
```
Algorithm → Source program → Compiler → Assembly / ISA → Assembler → Object code → Loader → ISA binary → Microarchitecture → Physical execution → Signals → Transistors
```
The ISA sits **above** the microarchitecture: it is the contract that the compiler and higher‑level software must obey, while the microarchitecture fills in the engineering details that satisfy that contract.

## Information the Compiler Needs About the Microarchitecture

A compiler must generate code that is *correct* on any implementation of the target ISA, but to produce *efficient* code it also benefits from micro‑architectural knowledge.  The required information can be divided into two categories:

### 1. Correctness‑preserving information
For functional correctness the compiler only needs the ISA definition itself.  It must know the exact semantics of each instruction, the size and alignment restrictions of memory accesses, and the set of registers that are architecturally visible.  In addition, the compiler must be aware of any **architectural constraints** that are *microarchitectural* in nature, such as:
- **Memory consistency model** (e.g., total‑store‑order, release‑acquire semantics).  The compiler inserts appropriate barriers or fences based on the model.
- **Privileged instruction set** and *system‑call* conventions; misuse would lead to traps.
- **Exception/interrupt behavior** that may affect generated control‑flow (e.g., division‑by‑zero traps).
These constraints are part of the ISA specification but are usually derived from the underlying microarchitecture.

### 2. Performance‑optimising information
To generate high‑performance code the compiler exploits detailed microarchitectural characteristics:
- **Pipeline depth and latency** of each instruction (e.g., integer add = 1 cycle, multiplication = 3 cycles).  This guides instruction scheduling and latency hiding.
- **Throughput and issue width** (how many instructions can be dispatched per cycle).  The compiler may unroll loops or pack independent operations to keep the issue slots busy.
- **Register‑file size and renaming capabilities**.  Knowing the number of physical registers helps the register allocator avoid spills.
- **Cache hierarchy parameters** (line size, associativity, latency).  The compiler performs cache‑aware tiling, prefetch insertion, and data layout transformations.
- **Branch predictor type** and misprediction penalty.  This influences branch‑placement strategies, if‑conversion, and the use of conditional‑move instructions.
- **Supported SIMD / vector extensions** and their vector‑length, lane‑width, and latency.  The compiler emits vectorized loops accordingly.
- **Micro‑coded vs. hard‑wired instruction implementations**.  Some complex instructions may have higher latency; the compiler can replace them with sequences of faster micro‑operations.
- **Power‑saving modes or frequency scaling** that affect timing assumptions; the compiler may insert hints for dynamic‑frequency scaling.

Collectively, these details allow the compiler to perform **instruction selection**, **register allocation**, **instruction scheduling**, **loop transformation**, and **code layout** in a way that matches the performance profile of the target microarchitecture while still respecting the ISA contract.

---

**Summary** – The ISA defines *what* the programmer can express; the microarchitecture defines *how* those expressions are realized in hardware.  For functional correctness the compiler needs only the ISA semantics, but to produce efficient machine code it must be supplied with quantitative microarchitectural data such as latencies, throughputs, pipeline structure, register resources, cache characteristics, and branch‑prediction behavior.
