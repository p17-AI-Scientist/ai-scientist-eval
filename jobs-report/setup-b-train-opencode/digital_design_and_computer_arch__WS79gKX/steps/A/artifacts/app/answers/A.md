# Question A: Microarchitecture vs. ISA (10 points)

## 1. Difference Between Microarchitecture and ISA Levels

In the **transformation hierarchy** of computer design, the **Instruction Set Architecture (ISA)** and **microarchitecture** occupy distinct, successive levels of abstraction:

### ISA Level (What the machine does)

The ISA defines the **programmer-visible interface** of the processor. It specifies:

- The set of **instructions** the processor can execute (e.g., MIPS, RISC-V, x86), including their opcodes, formats, and semantics.
- The **register file** visible to the programmer (general-purpose registers, status flags, etc.).
- The **memory model** (addressing modes, byte ordering/endianness, memory consistency semantics).
- The **exception and interrupt model** (which events cause traps, how the processor state is saved and restored).
- The **I/O mechanism** (memory-mapped I/O vs. isolated I/O).

The ISA is a contract between hardware and software: any program written for a given ISA must behave identically regardless of which microarchitecture implements it. Two processors sharing the same ISA may have completely different internal designs, yet both will produce the same observable results for any valid program.

### Microarchitecture Level (How the machine does it)

The microarchitecture is the **concrete hardware realization** of a given ISA. It specifies:

- The **datapath**: functional units (ALU, floating-point unit, load/store unit), registers, buses, and the wiring between them that actually performs computation and data movement.
- The **control logic**: how instructions are decoded, how the control signals for the datapath are generated (via hardwired control or a microprogrammed control store), and how the processor sequences through instruction execution.
- **Pipeline organization**: how many stages exist, how data forwarding/bypassing is implemented, how hazard detection works.
- **Cache hierarchy**: presence of L1/L2 caches, their sizes, associativity, and replacement policies.
- **Branch prediction** mechanisms and **superscalar/Out-of-Order** execution capabilities.
- Any **parallelism** features (multiple ALUs, vector/SIMD units, simultaneous multithreading).

Multiple different microarchitectures can implement the same ISA. For example, both Intel's Core and AMD's Zen families implement the x86-64 ISA, but with entirely different microarchitectural implementations.

### Key Distinction

> **The ISA defines *what* computations are possible and how they are expressed; the microarchitecture defines *how* those computations are physically carried out.**

The ISA is abstract and software-facing. The microarchitecture is concrete and hardware-facing. The transformation from ISA to microarchitecture is a design activity performed by the hardware designer, not by the compiler (at least not in the traditional compilation pipeline). The ISA remains constant across microarchitectural evolution, which is why a binary compiled for one microarchitecture will run — potentially at a different performance level — on any other microarchitecture implementing the same ISA.

---

## 2. What Information the Compiler Needs About the Microarchitecture

Although the compiler's primary job is to translate a high-level program into correct ISA-level code (which it achieves by knowing the ISA), the compiler **must also know certain details about the target microarchitecture** to generate code that is not only correct but *efficient*. Specifically, the compiler needs:

### (a) Instruction Latency and Throughput (Cycle Counts)

The compiler needs to know the **execution latency** (how many cycles an instruction takes from start to when its result is ready) and **throughput** (how many instructions of a given type can be issued per cycle) for each instruction on the target microarchitecture. This information is essential for:

- **Instruction scheduling**: reordering independent instructions to keep the pipeline full and avoid stalls. For example, in a pipelined processor where a `LOAD` instruction has a latency of 4 cycles, the compiler should place independent instructions between the load and its use to fill those idle cycles.
- **Software pipelining** and loop unrolling decisions, which depend on the relationship between loop-carried dependencies and the instruction latencies on the target.

### (b) Pipeline Hazards and Structure

The compiler needs to understand the **pipeline structure** of the target microarchitecture:

- **Structural hazards**: Which functional units are shared and how many of each exist? If there is only one load/store unit, the compiler must avoid issuing two memory operations in the same cycle when possible.
- **Data hazards**: What forwarding/bypassing paths exist? If the microarchitecture does not support forwarding from the ALU to itself in the same cycle, a use immediately following a definition will stall, and the compiler may need to insert a NOP or reorder instructions.
- **Control hazards**: What branch prediction mechanism is used? This affects the cost of mispredicted branches and can influence decisions such as whether to unroll a loop or use branchless conditional moves.

### (c) Register File Size

The number of **general-purpose registers** available in the microarchitecture's visible register file is critical. A microarchitecture with 32 registers (e.g., MIPS, RISC-V) allows the compiler to keep more variables in registers across basic blocks, reducing memory accesses. A microarchitecture with fewer registers forces the compiler to emit more register spills to memory, increasing the pressure on the load/store pipeline. The register size is technically an ISA detail, but the *availability* and *naming convention* of registers may vary between microarchitectures even within the same ISA (e.g., x86-64 provides 16 general-purpose registers by default, but advanced code generation can leverage additional registers via specific instruction encodings or ABI extensions).

### (d) Cache and Memory Hierarchy Parameters

The compiler needs knowledge of the **cache hierarchy** to optimize memory access patterns:

- **Cache sizes** (L1, L2, L3): The compiler can use this information for loop tiling/blocking to keep working sets within the cache. For example, the compiler may choose a tile size that fits within the L1 data cache to maximize spatial and temporal locality.
- **Cache associativity and line size**: This affects stride selection for array accesses. With a direct-mapped L1 cache of a given associativity, the compiler can avoid stride values that cause frequent cache conflicts (thrashing).
- **Memory bandwidth and latency**: This influences decisions about prefetching strategies and the trade-off between computation and data movement.

### (e) Instruction Set Extensions (SIMD, Vector Units)

If the microarchitecture supports **vector/SIMD extensions** (e.g., SSE, AVX, NEON), the compiler needs to know which extensions are available so it can emit vectorized instructions for loop bodies that operate on arrays of data. This is a form of microarchitecture-specific optimization, enabled by the ISA extension.

### (f) Branch Prediction and Speculative Execution Support

The compiler may need to know whether the microarchitecture supports **speculative execution** and **branch prediction**. On microarchitectures with deep pipelines and sophisticated branch predictors, the cost of a branch misprediction is very high (the pipeline must be drained and refilled). This influences the compiler's preference for:

- Using conditional moves (`CMOV` in x86) instead of branches.
- Restructuring conditionals to be predictable.
- Avoiding complex branching in favor of straight-line code.

### (g) ABI and Calling Convention Conventions

The **Application Binary Interface** (ABI) — which specifies which registers are caller-saved vs. callee-saved, how arguments are passed, and where the stack frame is laid out — is tied to the ISA but its details are often microarchitecture-dependent. For example, the System V AMD64 ABI and the Windows x64 ABI both implement x86-64 but differ in which registers are callee-saved. The compiler must follow the correct ABI for the target platform.

---

## Summary

| Aspect | ISA Level | Microarchitecture Level |
|--------|-----------|------------------------|
| **Purpose** | Defines the programmer-visible interface | Defines the concrete hardware implementation |
| **Instructions** | What instructions exist and their semantics | How instructions are implemented and their timing |
| **Registers** | Which registers exist and their role | How many are actually implemented, register file organization |
| **Performance** | No performance specification | Latency, throughput, pipeline depth, cache structure |
| **Compiler's ISA knowledge** | Mandatory — the program must be correct | Selective — for optimization, not correctness |

The compiler *must* know the ISA to generate correct code. It *should* know the microarchitecture to generate *efficient* code. The gap between these two levels is precisely where hardware-software co-design, compiler optimization, and performance engineering take place.
