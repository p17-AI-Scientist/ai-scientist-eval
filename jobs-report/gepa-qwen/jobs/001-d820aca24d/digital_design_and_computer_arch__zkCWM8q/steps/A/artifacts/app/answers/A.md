# Question A: Microarchitecture vs. ISA (10 points)

## Difference between the Microarchitecture Level and the ISA Level

In the **transformation hierarchy** of a computer system, the **Instruction Set Architecture (ISA)** and the **microarchitecture** represent two distinct levels of abstraction:

### ISA Level

The **ISA** (Instruction Set Architecture) defines the *abstract interface* between software and hardware. It specifies:

- The set of instructions that a processor can execute (the instruction repertoire: e.g., load, store, add, branch, etc.).
- The format and encoding of each instruction (opcode, operand fields, addressing modes).
- The architectural state visible to software: the register file (number of registers, their widths, and semantics), memory model, exception/interrupt handling mechanism, and I/O model.
- Data types, instruction semantics (i.e., what each instruction does in terms of architectural state changes), and the calling convention.

The ISA is the contract between the compiler (software) and the machine (hardware). As long as the ISA is preserved, any microarchitectural implementation is valid — this is the principle of **binary compatibility**.

### Microarchitecture Level

The **microarchitecture** is a *concrete implementation* of the ISA. It defines *how* the ISA is realized in hardware. Two machines with the same ISA can have completely different microarchitectures. The microarchitecture specifies:

- The datapath: functional units (ALU, multiplier, load/store unit), registers, buses, and interconnects that actually perform operations.
- The control logic: how instructions are fetched, decoded, executed, and written back (e.g., single-cycle, multi-cycle, or pipelined control).
- The execution model: whether execution is sequential, superscalar, out-of-order, or speculative (branch prediction, out-of-order issue, register renaming).
- Caching and memory hierarchy: cache sizes, associativity, replacement policies, coherence protocols.
- Parallelism mechanisms: instruction-level parallelism (ILP), vector/SIMD units, multiple cores, hyper-threading.

### Key Distinction

The **ISA** is about *what* the machine does (the observable behavior from a programmer's perspective), while **microarchitecture** is about *how* it does it (the internal hardware design choices). A compiler only needs to know the ISA — it has no knowledge of, and must not depend on, microarchitectural details, because the same ISA binary must run correctly on any conforming microarchitecture.

---

## Information the Compiler Needs to Know About the Microarchitecture

Although a correctly designed compiler should generate ISA-level code that is portable across all microarchitectures implementing the same ISA, in practice a compiler must know certain details about the **target microarchitecture** in order to compile a program *correctly and efficiently*. This information is needed primarily for optimization and code generation decisions. Specifically, the compiler needs to know:

### 1. Instruction Latencies and Throughput
The compiler needs the latency (number of cycles between an instruction producing a result and a subsequent instruction consuming it) and throughput (how often a particular instruction can be issued) of each ISA instruction on the target microarchitecture. This information enables the compiler to perform effective instruction scheduling, fill pipeline bubbles, and order instructions to maximize instruction-level parallelism (ILP) — for example, by reordering independent instructions to bridge dependency gaps caused by long-latency operations such as loads or multiplies.

### 2. Pipeline Structure and Hazards
The compiler needs to understand the pipeline stages, structural hazards (e.g., a single load/store unit shared by load and store instructions), data hazards, and control hazards of the microarchitecture. This knowledge informs instruction scheduling and reordering to minimize stalls. For instance, if a pipeline has a 3-cycle load latency, the compiler may reorder subsequent independent instructions to hide that latency.

### 3. Register File Size
The compiler needs to know the number of available architectural registers (e.g., 16 general-purpose registers on MIPS R2000 vs. 32 on x86-64). This directly affects register allocation: with fewer registers, the compiler must emit more spill-to-memory code, which impacts performance. While the ISA defines the register count, different implementations of the same ISA conceptually (e.g., MIPS I vs. MIPS III) may expose different register widths (32-bit vs. 64-bit), and the compiler must target the right width.

### 4. Calling Convention Details
Although the calling convention is technically part of the ABI (Application Binary Interface), which sits between the ISA and the microarchitecture, the compiler must know how parameters are passed (registers vs. stack, which registers are caller-saved vs. callee-saved), return values are communicated, and the stack frame is laid out. These conventions are influenced by microarchitectural characteristics (e.g., register abundance) and are critical for generating correct function calls.

### 5. Alignment and Memory Access Constraints
The compiler must know whether the microarchitecture imposes alignment requirements on memory accesses (e.g., word-aligned loads) and whether unaligned accesses are supported (and at what performance cost). This affects how structures and arrays are laid out in memory and whether padding is needed.

### 6. Cache and Memory Hierarchy Characteristics
While not strictly needed for *correct* compilation, the compiler needs cache size and associativity information for optimization purposes (e.g., loop tiling/blocking to improve cache locality). Without knowledge of cache hierarchy, the compiler cannot generate memory-access patterns that minimize cache misses, which is essential for achieving good performance on modern microarchitectures.

### 7. Special Instructions and Hardware Features
The compiler needs to know which ISA extensions are available (e.g., SIMD/VECTOR instructions, hardware multiply-accumulate, branch hint instructions) and which are not, so it can choose the appropriate instruction sequences. It also needs to know about hardware features like branch predictors (to decide whether to emit branch hints) or hardware prefetchers (to guide memory access patterns).

### Summary

In short, the compiler must know the **microarchitecture to generate efficient code** — particularly instruction latencies, throughput, pipeline structure, register count, and calling conventions. These details enable effective optimization (instruction scheduling, register allocation, loop unrolling, cache-aware transformations). However, the compiler does **not** need to know microarchitectural internals such as cache line size, pipeline depth, or out-of-order execution engine design to generate *correct* code, because correctness is determined solely by the ISA semantics. The distinction is between generating *correctly functioning* code (ISA-only knowledge required) and generating *high-performance* code (microarchitecture-aware optimization required).
