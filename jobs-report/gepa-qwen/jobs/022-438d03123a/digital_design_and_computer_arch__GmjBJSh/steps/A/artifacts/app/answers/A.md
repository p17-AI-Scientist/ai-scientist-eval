# Question A — Microarchitecture vs. ISA

## 1. Difference between the Microarchitecture Level and the ISA Level

The **transformation hierarchy** in computer design progresses from a high-level program toward the physical hardware. Two adjacent levels in this hierarchy are the **ISA (Instruction Set Architecture) level** and the **microarchitecture level**.

### ISA Level

The ISA is the **abstract interface** between software and hardware. It defines *what* the processor does, but not *how* it does it. Formally, the ISA specifies:

- The **instruction repertoire**: the complete set of operations (load, store, arithmetic, branch, etc.) that a programmer or compiler may issue.
- The **encoding** of each instruction (opcode, register specifiers, immediates).
- The **register file**: the number, names, and types of architectural registers, along with their size (e.g., 32-bit or 64-bit).
- The **memory model**: the addressing modes, alignment requirements, and memory ordering semantics (e.g., sequential consistency, TSO, weak).
- The **exception and interrupt behavior**: what conditions trigger exceptions, and how control is transferred.
- The **visible state**: the set of processor state that a correctly-running program can observe and rely upon.

In short, the ISA is the **programmer-visible contract**. Two processors can implement the same ISA while differing radically in their internal design.

### Microarchitecture Level

The microarchitecture (sometimes called *computer organization*) is the **concrete realization** of the ISA within a particular processor implementation. It specifies *how* the ISA is executed in hardware. Key aspects include:

- **Datapath**: the actual hardware components — functional units (ALUs, FPUs), register files, bypass/forwarding networks, load/store units, cache memories, and the interconnect between them.
- **Control logic**: how instructions are fetched, decoded, dispatched, and executed. This includes the pipeline stages, the scheduler (for out-of-order execution), branch predictors, and the commit/reorder logic.
- **Performance structures**: cache hierarchies (L1, L2, L3 sizes, associativity, block sizes), TLBs, and branch prediction tables.
- **Parallelism mechanisms**: superscalar width (how many instructions can issue per cycle), out-of-order execution, speculative execution, VLIW scheduling, multi-core interleaving.

Two processors may share the same ISA (e.g., x86 or RISC-V) while implementing it as a **simple in-order single-issue pipeline** (e.g., a microcontroller) or as a **wide out-of-order superscalar with deep pipelines, large caches, and sophisticated branch prediction** (e.g., a modern server CPU). They are microarchitecture-different but ISA-compatible.

### Summary of the Distinction

| Property | ISA Level | Microarchitecture Level |
|---|---|---|
| Role | Defines *what* the machine does | Defines *how* the machine does it |
| Visibility | Programmer/compiler-visible | Hardware-implementation detail |
| Stability | Stable contract across generations | Varies freely between implementations |
| Example | "add r1, r2, r3" adds r2 and r3 into r1 | "ALU #2 executes this in 1 cycle, forwarding from EX/MEM pipeline register" |

---

## 2. What the Compiler Must Know About the Microarchitecture

The compiler's primary job is to translate source-level operations into ISA instructions. In doing so, it must be aware of the microarchitecture to generate code that runs efficiently. The specific information it needs includes:

### (a) Available Instructions and Their Properties

- **Which instructions exist**: The compiler must know the full instruction set (e.g., does the target support a fused multiply-add? A population-count? A specific bit-manipulation instruction?).
- **Instruction latencies**: How many cycles each instruction type takes from issue to result availability. This drives instruction scheduling — the compiler reorders independent instructions to fill pipeline stalls.
- **Instruction throughput / issue rates**: How many instructions of each type can be issued (or executed) per cycle. If a functional unit is a bottleneck (e.g., only one FP multiply can issue per cycle), the compiler must avoid creating a chain of dependent multiply instructions that exceeds that rate.
- **Encoding constraints**: Instruction size and opcode/operand format, which affect code density and instruction fetch bandwidth.

### (b) Register File Structure

- **Number of architectural registers**: If the ISA provides only 16 general-purpose registers (e.g., MIPS), register allocation is tight and spill code becomes more frequent. If there are 32 (e.g., RISC-V) or 128 (e.g., x86-64 SSE/AVX), register pressure is lower.
- **Types of registers**: Separate integer and floating-point register banks, or vector/SIMD registers, affect how data moves between computations.
- **Calling conventions**: Which registers are caller-saved versus callee-saved dictates the prologue/epilogue the compiler must emit.

### (c) Pipeline and Execution Structure

- **Pipeline depth and hazard characteristics**: In a simple 5-stage pipeline, the compiler knows that a load-to-use dependency incurs a 1-cycle structural stall (or requires a `nop`). In a deep superscalar pipeline, hazards are handled in hardware by the reorder buffer and reservation stations, but the compiler still benefits from knowing the reorder buffer depth to schedule far-apart dependent instructions.
- **Out-of-order vs. in-order execution**: On an in-order core, the compiler must do more aggressive instruction scheduling to hide latency. On an out-of-order core, the hardware reorders, so the compiler's scheduling burden is reduced (though it still matters for code size and power).
- **Branch prediction assumptions**: The compiler may emit branch hint instructions or prefer conditional-move (`cmov`/`sel`) over branches when branches are hard to predict.
- **Functional-unit counts**: How many integer ALUs, FP units, load/store units are available determines the maximum parallelism the compiler's scheduler can exploit.

### (d) Memory System Hierarchy

- **Cache hierarchy**: Cache sizes, associativity, block (line) size, and replacement policies affect the compiler's loop transformation strategies (e.g., loop tiling/blocking to improve cache locality).
- **TLB configuration**: The compiler may insert `prefetch` instructions or restructure data layouts to reduce TLB misses.
- **Memory ordering model**: On weakly-ordered architectures (e.g., ARM, Power), the compiler must insert appropriate memory barrier instructions for synchronization.
- **Store buffer / load-store queue sizes**: These affect how deep the compiler can reorder memory operations before running out of hardware support.

### (e) Other Microarchitecture-Sensitive Information

- **Alignment requirements**: Some microarchitectures fault or penalize misaligned accesses; others handle them in microcode. The compiler generates appropriate `align` directives or adjusts data layout.
- **Variable-latency instructions**: On some x86 processors, an instruction like `bsf` or `sqrt` has variable latency depending on operand values; the compiler may choose a worst-case latency for scheduling.
- **Power and thermal characteristics** (in modern compilers): Instruction energy costs and thermal design limits may influence scheduling choices.

### In Summary

The compiler needs to know the microarchitecture's **performance characteristics** — latencies, throughputs, resource counts, cache structure, and memory semantics — so that it can make informed decisions about instruction scheduling, register allocation, loop transformations, and code layout. These microarchitecture-dependent optimizations are the reason that the *same ISA* can produce code with widely different performance on different processor implementations.
