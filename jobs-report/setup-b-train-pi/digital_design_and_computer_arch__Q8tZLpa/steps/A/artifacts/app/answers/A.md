# Question A: Microarchitecture vs. ISA

## 1. Difference between the Microarchitecture Level and the ISA Level

In the transformation hierarchy of a computer system, the **ISA (Instruction Set Architecture)** and **microarchitecture** occupy two distinct but closely related abstraction layers. Understanding the distinction is fundamental to computer organization.

### ISA (Instruction Set Architecture)

The ISA is the **interface** between software and hardware. It defines the programmer-visible state of the processor and the operations that software may perform on that state. Specifically, the ISA specifies:

- The **set of instructions** the processor supports (e.g., `ADD`, `LOAD`, `STORE`, `JMP`, `MUL`), including their opcodes and encoding format.
- The **register file** visible to the programmer (e.g., 16 general-purpose registers in MIPS, or 16 integer registers in RISC-V), including their width, meaning, and calling conventions.
- The **memory model**, including addressing modes, byte ordering (endianness), and memory-mapped I/O conventions.
- The **exception and interrupt model**, including how exceptions are raised, the exception vector table, and the behavior of privileged modes.
- The **semantic behavior** of each instruction — i.e., what state transition it effects (e.g., `ADD $t1, $t2, $t3` means `R[$t1] ← R[$t2] + R[$t3]`).

In short, the ISA defines **what** the machine does, not **how** it does it.

### Microarchitecture

The microarchitecture is the **concrete implementation** of the ISA. It describes the physical hardware structures and the data paths, control logic, and timing that realize the ISA's semantics. Two processors can implement the same ISA with entirely different microarchitectures. The microarchitecture specifies:

- The **datapath**: the physical registers, ALUs, multipliers, load-store units, cache hierarchies, and interconnecting buses.
- The **control logic**: whether instructions are executed in a single-cycle, multi-cycle, or pipelined fashion; the presence of forwarding/bypassing networks, hazard detection units, and branch prediction mechanisms.
- **Performance characteristics**: clock frequency, instruction-level parallelism (superscalar execution, out-of-order execution), pipeline depth, cache sizes and associativity, branch predictor accuracy, and throughput/latency of individual operations.
- **Power and area trade-offs**: the silicon area, power consumption, and thermal design power of the implementation.

In short, the microarchitecture specifies **how** the ISA is implemented in hardware.

### Key Illustration: Two Microarchitectures, One ISA

A classic example is the MIPS ISA. Both the original MIPS R2000 (a simple in-order, non-pipelined or shallowly-pipelined design) and modern MIPS implementations (superscalar, out-of-order, with deep pipelines, large caches, and speculative execution) implement the same ISA. Programs compiled for MIPS run identically on both — the ISA guarantees correct semantic behavior — but their performance (throughput, latency, power, cost) differs dramatically because of their different microarchitectures.

### Formal Relationship

One can think of the relationship as follows:

- **ISA ⟶ microarchitecture**: A many-to-one mapping. Many distinct microarchitectures can implement the same ISA.
- The ISA acts as a **contract** between the software (compiler and programmer) and the hardware (microarchitect). As long as the microarchitecture preserves the ISA semantics, any microarchitectural optimization is transparent to software.
- Microarchitectural changes (pipelining, out-of-order execution, cache hierarchies) may introduce subtle differences in **timing** (e.g., pipeline bubbles, cache misses causing stalls) but **must not** change the observable program state defined by the ISA (registers, memory, and exceptions in the program-visible order).

---

## 2. What Information Does the Compiler Need to Know About the Microarchitecture?

Although the ISA provides the semantic contract, a compiler must be aware of several microarchitectural details to generate **efficient** (and in some cases, **correct**) machine code. These include:

### (a) Instruction Latency and Throughput

The compiler needs to know the **latency** of each instruction (how many clock cycles elapse from when an instruction's operands are available to when its result is produced) and the **throughput** (how many instructions of a given type can be issued per cycle). These values determine:

- The minimum loop-carried dependency chain length, which bounds the maximum achievable performance.
- Whether a schedule with adequate instruction-level parallelism (ILP) is possible.
- The need for software pipelining or loop unrolling to hide latency.

For example, on a superscalar processor where integer `ADD` has latency 1 and throughput 1, but `MUL` has latency 3 and throughput 1, the compiler may unroll loops to expose independent `MUL` operations for parallel execution.

### (b) Pipeline Structure and Hazards

If the target microarchitecture uses pipelining, the compiler must understand:

- **Structural hazards**: whether multiple instructions can simultaneously use the same hardware unit. For instance, in a pipeline where both instruction fetch and data fetch use the same cache port, issuing a `LOAD` in the same cycle as an `IFETCH` may cause a stall.
- **Data hazards**: whether forwarding/bypassing hardware exists between pipeline stages. On a MIPS pipeline with full forwarding, a `LOAD` followed immediately by a dependent use incurs a one-cycle bubble (load-use hazard), whereas an `ADD` followed by a dependent `ADD` incurs no bubble. The compiler may insert `NOP` instructions or reorder instructions to fill these bubbles.
- **Control hazards**: whether a branch predictor is present. With a static predictor (e.g., backward branches taken, forward branches not taken), the compiler may rearrange conditional branches to minimize misprediction penalties.

### (c) Cache Hierarchy Characteristics

Modern microarchitectures feature multi-level cache hierarchies (L1, L2, possibly L3). The compiler benefits from knowing:

- **Cache sizes** (L1 instruction and data cache capacity, L2 capacity).
- **Cache associativity** (e.g., 2-way set-associative L1, 8-way L2) and **line/block size** (e.g., 64 bytes).
- Whether the L1 instruction and data caches are **separate** (Harvard-style, as in MIPS and RISC-V L1) or **unified** (von Neumann-style).

These parameters enable the compiler to perform cache-conscious optimizations:

- **Loop tiling/blocking** to improve spatial and temporal locality by keeping data within the L1 cache.
- **Loop interchange** in nested loops to maximize stride-1 access patterns, which align with cache line prefetching.
- **Array padding/alignment** to avoid capacity and conflict misses caused by poor mapping to cache sets.
- **Prefetching**: inserting `prefetch` instructions to load data into the cache before it is needed, hiding memory latency.

### (d) Register File Size

The compiler needs to know the number of **programmable registers** available. This determines the register allocation problem:

- With only 16 registers (MIPS, classic RISC-V RV32I), register spilling to memory is frequent, and the compiler must be aggressive about register allocation (e.g., using graph-coloring allocation).
- With 32 registers (x86-64, RISC-V RV64 with 32 general-purpose registers), spilling is reduced, and more temporaries can live in registers, improving performance.
- Some architectures provide special-purpose registers (e.g., x86's segment registers, or MIPS's `hi`/`lo` registers for multiply/divide), which the compiler must avoid clobbering.

### (e) Calling Convention and ABI Details

Although the calling convention is part of the ABI (Application Binary Interface) that sits atop the ISA, its interaction with microarchitecture matters:

- How many registers are used for argument passing versus how many arguments are passed on the stack (e.g., RISC-V uses registers `$a0`–`$a7` for the first 8 integer/pointer arguments, while x86-64 uses six registers `rdi`, `rsi`, `rdx`, `rcx`, `r8`, `r9`).
- Whether there are caller-saved versus callee-saved register conventions, which affects prologue/epilogue cost and register allocation strategy.

### (f) Special Microarchitectural Features

Depending on the target, the compiler may also need to know:

- **Branch predictor characteristics**: the size and type of the branch predictor (e.g., bimodal, PHT, GShare, TAGE) can influence whether certain branching patterns should be avoided in performance-critical code.
- **Vector/SIMD units**: if the ISA includes SIMD extensions (e.g., MIPS DSP ASE, RISC-V V extension, or when the compiler targets a specific SIMD ISA like AVX-2 or NEON), the compiler needs to know the vector register width, supported instruction latencies, and throughput.
- **Memory ordering**: the microarchitecture's memory consistency model (e.g., total store order vs. weaker models) may affect the correctness of concurrent programs compiled without explicit memory barriers, even if the ISA defines a single memory model.

### Summary

In essence, the compiler **must** know the ISA to generate correct code. However, to generate **high-performance** code, the compiler must also be aware of the target microarchitecture's characteristics — particularly instruction latencies, pipeline behavior, cache hierarchy, and register file size — so that it can perform optimizations such as instruction scheduling, loop unrolling and tiling, cache-oblivious vs. cache-aware data layout, and register allocation that exploit the specific hardware's strengths and avoid its weaknesses.
