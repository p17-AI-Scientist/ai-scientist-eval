# Question A — Microarchitecture vs. ISA (10 points)

## Difference Between Microarchitecture Level and ISA Level

The transformation hierarchy in computer architecture is organized as a series of abstraction layers. Two adjacent and fundamental layers are the **microarchitecture level** and the **ISA (Instruction Set Architecture) level**.

### ISA Level

The ISA defines the **abstract interface** between software and hardware. It specifies:

- The set of instructions the processor can execute, together with their binary encodings.
- The programmer-visible state of the machine: the registers (integer, floating-point, etc.), memory address space, and special-purpose registers (e.g., condition codes).
- The semantics of each instruction — what effect executing the instruction has on the machine state (e.g., how `ADD r1, r2, r3` modifies `r1`).
- Data types, calling conventions, and exception/interrupt handling models.

The ISA is a contract: any implementation that conforms to the ISA must produce **identical observable behavior** for all conforming programs, regardless of how it achieves that behavior internally. Classic examples are MIPS, x86, RISC-V, and ARM. A program compiled for the MIPS ISA should run correctly on any MIPS-compliant processor, even if those processors have very different internal designs.

### Microarchitecture Level

The microarchitecture (also called the **implementation** or **computer**) defines **how the ISA is physically realized** in hardware. It determines:

- The organization of the datapath: number and type of ALUs, functional units, register file organization, bypassing/ex forwarding networks, memory hierarchy (caches, TLBs, prefetchers).
- The control logic: whether the processor uses a single-cycle, multi-cycle, or pipelined design; the depth and stages of a pipeline; support for superscalar execution (multiple instructions issued per cycle); out-of-order execution; branch prediction strategies; speculative execution.
- Cache policies, cache sizes and associativity, virtual memory hardware, and the interconnect structure.
- Power, performance, and area characteristics of the design.

Multiple microarchitectures can implement the same ISA. For example, the x86 ISA is implemented in Intel's Core i7 (deep pipeline, out-of-order execution, large caches) and in older Intel Atom chips (in-order, low-power, small pipeline). Both implement the same x86 instruction set and are binary-compatible, but they have very different performance, power, and internal structures.

### Summary of the Difference

| Aspect | ISA Level | Microarchitecture Level |
|---|---|---|
| **Role** | Software–hardware interface | Physical realization of the interface |
| **Visibility** | Programmer-visible | Implementation-internal |
| **Stability** | Relatively stable; changes break software compatibility | Highly mutable; evolves across product generations without breaking software |
| **Determines** | What the machine computes | How fast and in what hardware form the machine computes it |
| **Example** | RISC-V `add` instruction: `rd = rs1 + rs2` | A 5-stage in-order pipeline with single ALU; or a superscalar out-of-order core with multiple ALUs and register renaming |

The key principle is that the ISA provides a **stable abstraction boundary** so that software can be written and compiled independently of the underlying hardware details, while the microarchitecture can be refined or redesigned without requiring any changes to software.

## What the Compiler Needs to Know About the Microarchitecture

Although the compiler only needs to produce **ISA-correct** code to guarantee functional correctness, it must know substantial details about the target microarchitecture to produce **efficient** code. Specifically:

### 1. Instruction Set and Instruction Encodings
The compiler must know the exact ISA: the instruction encoding format (opcode, register fields, immediate fields), the full instruction repertoire, and the semantics of each instruction. This is the minimum required to generate correct code.

### 2. Register File Structure
- The **number and types** of available registers (e.g., 32 integer registers, 32 floating-point registers in MIPS; 16 integer registers in the classic 5-stage MIPS pipeline).
- **Register naming and numberings** (which registers are which in the encoding).
- Whether **register renaming** or other microarchitectural register allocation strategies are available at runtime — though this does not change the ISA-visible register count, it informs the compiler about how much register pressure it can realistically tolerate in practice.

### 3. Pipeline Structure and Instruction Latencies
- The **latency** (in cycles) of each instruction type: e.g., an integer add might have a latency of 1 cycle, while a load from L1 cache might take 4–5 cycles.
- The **throughput** (issuing rate) of each functional unit: e.g., a superscalar processor might issue one load and one ALU instruction per cycle, while an in-order single-issue pipeline issues one instruction per cycle.
- **Data hazards and structural hazards**: whether forwarding/bypassing is available between which stages and which functional units, so the compiler can decide whether to insert `NOP`s (or whether it must reorder instructions to avoid stalls).

### 4. Functional Units and Superscalar Width
- How many and what types of functional units exist (ALUs, multipliers, load/store units, branch units, SIMD/vector units).
- The **issuing width** (how many instructions can be dispatched per cycle), which determines the degree of instruction-level parallelism (ILP) that the hardware can exploit. This informs the compiler's instruction scheduling and loop unrolling decisions.

### 5. Memory Hierarchy
- Cache sizes, associativity, line/block sizes, and latency of each cache level (L1, L2, L3) and main memory.
- Whether the cache is **virtual or physical**, and whether there is a TLB.
- This information enables the compiler to optimize **data layout** (e.g., structure-of-arrays vs. array-of-structures), perform **loop tiling** and **loop unrolling** to improve cache utilization, and reorder memory accesses to exploit prefetching opportunities.

### 6. Branch Prediction and Control Hazards
- Whether the hardware supports branch prediction, and if so, whether it uses static (always-take, always-not-take), static bimodal, or dynamic (two-level, tournament) prediction.
- The **misprediction penalty** (how many cycles are lost on a branch misprediction).
- This information guides the compiler's choice of branch direction, loop structure, and whether to use branchless (conditional move / select) instructions instead of branches where beneficial.

### 7. Calling Convention and ABI Details
- Which registers are **caller-saved** vs. **callee-saved** (e.g., MIPS `t0–t7` are caller-saved; `s0–s7` are callee-saved).
- The stack frame layout, argument passing conventions (registers vs. stack), and return-address handling.
- While some of this is part of the ABI (which sits between ISA and microarchitecture), the exact register allocation for call/return directly affects register allocation decisions in the compiler.

### 8. Special Features
- Support for SIMD/vector instructions (e.g., SIMD ISA extensions like MIPS MSA, ARM NEON, x86 SSE/AVX).
- Atomic instructions, memory ordering models (especially important for weakly ordered architectures like ARM and RISC-V).
- Debug and privilege-mode support (e.g., trap handling).

## Conclusion

The compiler **always** needs to know the ISA in full to generate correct code. It needs to know the microarchitecture to generate **efficient** code — in other words, the ISA determines *what* code is produced, while the microarchitecture determines *how well* that code will execute. A compiler targeting only the ISA can in principle run on any conforming microarchitecture, but its performance will vary dramatically depending on the specific microarchitecture. Modern compilers (such as GCC, Clang, and ICC) use detailed target descriptions (often encoded in machine description files like GCC's `md` files or Clang's `X86.td`) to tailor code generation, scheduling, and optimization to a specific microarchitecture while still emitting standard ISA instructions.
