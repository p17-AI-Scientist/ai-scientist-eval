# Question A: Microarchitecture vs. ISA

## 1. Difference between the Microarchitecture Level and the ISA Level

In the transformation hierarchy of a computer system — from high-level program down to electrical signals — the **Instruction Set Architecture (ISA)** and the **microarchitecture** occupy two adjacent and fundamentally distinct levels of abstraction.

### ISA (Instruction Set Architecture)

The ISA is the **programmer-visible contract** between software and hardware. It specifies:

- The complete set of **instructions** (operation codes, their semantics, and the operations they perform).
- The **register file** visible to the programmer (number, width, and purpose of registers).
- The **memory model** (addressing modes, addressable memory space, data types, and endianness).
- The **exception and interrupt model** (which events can occur, what hardware state is saved, and the handler interface).
- The **I/O model** (memory-mapped vs. isolated I/O, instruction semantics for I/O).

The ISA is *abstract*: it says *what* a given instruction does, but it says nothing about *how* it is carried out. Two different processors may implement the same ISA (e.g., x86) while having entirely different microarchitectures.

### Microarchitecture

The microarchitecture (also called *computer organization* or *implementation*) is the **concrete realization** of the ISA within a specific processor. It determines *how* ISA instructions are executed at the hardware level. Details that belong to the microarchitecture include:

- **Pipelining**: How instructions are divided into stages (fetch, decode, execute, memory, write-back), how many stages exist, and how hazards (structural, data, control) are handled.
- **Superscalar execution**: Whether the processor can issue and execute multiple instructions per cycle, and the width of the issue ports.
- **Out-of-order (dynamic) execution**: Whether instructions are retired in program order while executing in an optimized order, including register renaming, instruction windows, and reservation stations.
- **Branch prediction**: Static or dynamic schemes used to resolve control hazards.
- **Cache and memory hierarchy**: Number of cache levels, cache sizes and associativity, write policies (write-through vs. write-back), and pre-fetching strategies.
- **Execution units**: The number and types of functional units available (integer ALUs, FP units, load/store units, SIMD units).
- **Register renaming**: The presence of a large physical register file to eliminate false dependencies.

Critically, **the microarchitecture is invisible to correct ISA-level programs**. Any program that correctly targets the ISA will behave identically (same inputs, same outputs, same architectural state) regardless of the underlying microarchitecture.

### Summary

| Aspect | ISA | Microarchitecture |
|--------|-----|-------------------|
| Role | Abstract interface | Concrete implementation |
| Question answered | *What* does the instruction do? | *How* is it executed? |
| Visibility | Programmer-visible | Programmer-invisible (transparent) |
| Variability | One ISA, many implementations | Many implementations per ISA |

---

## 2. What the Compiler Must Know about the Microarchitecture

Even though the microarchitecture is invisible to the *correctness* of compiled programs, a compiler must make extensive microarchitecture-dependent decisions to produce **efficient** code. The compiler's back-end (instruction selection, scheduling, and allocation) requires detailed knowledge of the following microarchitectural properties:

### (a) Instruction Latency and Throughput

The compiler must know the **latency** (number of cycles between an instruction's result becoming available and its consumers being able to use it) and the **throughput** (one instruction per *n* cycles on a given execution unit) of every instruction. This information is essential for **instruction scheduling** (both software pipelining and static scheduling) — the compiler must insert enough independent instructions or explicit no-ops between a producer and its consumer to avoid pipeline stalls caused by structural or data hazards.

*Example:* If a floating-point divide has a latency of 10 cycles and a throughput of 1 per 5 cycles, the compiler must ensure at least 10 cycles (or equivalently, at least two independent divides scheduled) between dependent uses to fully saturate the pipeline.

### (b) Pipeline Structure and Hazard Handling

The compiler must know the **number and organization of pipeline stages**, as well as the **types of hazards** it is expected to resolve statically:

- **Data hazards:** The compiler must know which forwarding/bypassing paths exist (e.g., can the ALU result be forwarded to the ALU input of the next cycle, or only to a later cycle?). Where forwarding is not available, the compiler may need to reorder instructions or insert NOPs.
- **Structural hazards:** If only one load/store unit exists, the compiler cannot schedule two memory operations in the same cycle and must interleave them.
- **Control hazards:** The compiler must know the depth of the pipeline to estimate the penalty of a taken branch. On architectures where the compiler is expected to emit branch target buffers or use delay slots (e.g., MIPS), it must know how many delay slots exist and how to fill them with useful instructions.

### (c) Register File Size

The **number of architecturally visible registers** directly affects register allocation. If the ISA exposes only 16 integer registers (as in RISC-V), the compiler must be more aggressive about spilling to memory than if the ISA exposes 32 or 128 (as in x86-64 or RISC-V with vector extensions). This is technically knowledge of the ISA, but the *spilling strategy* — whether to use single-store or prologue/epilogue spill code — is a microarchitectural cost/benefit decision.

### (d) Execution Unit Resources

The compiler must know the **number and types of functional units** available for parallel issue:

- How many integer ALUs?
- How many floating-point units?
- How many load/store units?
- Are there dedicated SIMD/vector units?

This knowledge is critical for **instruction-level parallelism (ILP) scheduling**. If a processor can issue two integer adds and one floating-point multiply per cycle from three separate execution ports, the compiler's scheduler can interleave integer and FP operations to keep all ports busy. If only one ALU exists, such interleaving provides no benefit.

### (e) Cache Hierarchy Characteristics

Although the cache is sometimes considered part of the memory system, its parameters profoundly affect compiler decisions:

- **Cache sizes and associativity:** The compiler can use this information for loop transformations (blocking/tiling, unrolling) to maximize spatial and temporal locality. For example, if the L1 data cache is 32 KiB with 64-byte lines, the compiler knows the block size and can align loop-carried accesses accordingly.
- **Cache hit/miss latency:** A miss penalty of 100 cycles justifies aggressive software pipelining and pre-fetching (e.g., inserting `prefetch` or `ldp` instructions ahead of the data's first use).
- **Write policy:** Write-back caches allow the compiler to defer stores (buffering), while write-through may require explicit cache management instructions.

### (f) Branch Prediction Assumptions

Compiler optimizations such as **if-conversion** (converting branches to conditional moves) and the decision to emit branch predictors for hot loops depend on the microarchitecture's static branch prediction accuracy. If the processor always predicts "not taken" (as in classic MIPS), the compiler should minimize branches that are actually taken in the hot path.

### (g) Alignment and Memory Access Constraints

Some microarchitectures penalize or even fault on misaligned memory accesses (e.g., older ARM, SPARC, or MIPS implementations). The compiler must therefore generate alignment-aware struct layouts, padding, and aligned load/store instructions where the microarchitecture demands it.

### (h) Instruction Set Extensions

Many ISAs provide vendor-specific extensions (e.g., Intel SSE/AVX, ARM NEON, RISC-V V). The compiler must know which extensions are available on the target microarchitecture to emit the most efficient instructions. Using a wide vector instruction instead of a scalar loop dramatically changes performance, and this is a microarchitecture-dependent optimization choice.

---

## Conclusion

The **ISA** defines *what* the machine does; the **microarchitecture** defines *how* it does it. The ISA provides a stable, transparent interface so that software compiled for one microarchitecture runs correctly on another. However, a compiler must possess deep knowledge of the target microarchitecture — instruction latencies, pipeline structure, execution units, cache hierarchy, branch prediction behavior, and alignment constraints — to perform effective instruction scheduling, register allocation, loop transformation, and code emission that achieves high performance on that specific processor. Without such microarchitectural awareness, a compiler would produce *correct* but potentially *very slow* code.
