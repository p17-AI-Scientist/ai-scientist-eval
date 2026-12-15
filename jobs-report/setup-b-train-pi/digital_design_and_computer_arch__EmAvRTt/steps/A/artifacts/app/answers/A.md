# Question A (10 points)

## Difference between Microarchitecture and ISA in the Transformation Hierarchy

In the **transformation hierarchy** of a computer system, the **Instruction Set Architecture (ISA)** and the **microarchitecture** occupy two distinct levels:

| Level | Primary Concern | What It Exposes | What It Hides |
|------|------------------|----------------|---------------|
| **ISA** | *Architectural* view of the machine. | • The programmer‑visible *instruction set* (mnemonics, binary op‑codes).<br>• Programmer‑visible *register file* (names, count, width).<br>• Defined *memory model* (addressing mode, byte‑ordering, alignment, privilege levels).<br>• Defined *behavior* of each instruction (semantics, side‑effects, exception conditions). | • Physical implementation details (pipeline depth, execution units, cache hierarchy, branch predictors, etc.).<br>• Timing details beyond the abstract latency model. |
| **Microarchitecture** | *Implementation* details that realize a given ISA. | • Physical datapaths, pipelines, functional units, cache structures, branch predictors, out‑of‑order engine, speculation logic, power‑gating, etc.<br>• Concrete timing information (cycle counts, resource contention, pipeline hazards). | • The abstract ISA specification – the exact set of instructions and their defined semantics. |

Thus, the ISA is a **contract** between hardware and software: any microarchitectural implementation must present exactly the same programmer‑visible behavior. The microarchitecture is the **realisation** of that contract, and can vary widely (e.g., in‑order vs. out‑of‑order, scalar vs. superscalar) while still exposing the same ISA.

## Information the Compiler Needs About the Microarchitecture

A compiler produces *correct* object code for a target ISA without knowing the exact microarchitecture. However, to generate **efficient** code and to guarantee correctness under the target’s timing and resource constraints, the compiler must be aware of several microarchitectural properties:

1. **Instruction Latency and Throughput**
   - The number of cycles an instruction takes to produce its result (latency) and how many instances can be issued per cycle (throughput).  This influences instruction scheduling and loop‑unrolling decisions.
2. **Pipeline Structure**
   - Depth of the pipeline, presence of stages that can cause *hazards* (e.g., load‑use delays).  The compiler may insert *nop*‑like instructions or reorder operations to avoid stalls.
3. **Functional‑Unit Availability**
   - Types and counts of ALUs, FUs, SIMD units, multiply‑accumulate units, etc.  Knowing which units can operate in parallel lets the compiler perform *instruction‑level parallelism* (ILP) scheduling.
4. **Branch Prediction Strategy**
   - Whether the processor uses static or dynamic branch prediction, the size of the branch‑target buffer, and mis‑prediction penalties.  This guides the placement of branch‑delay slots or the use of conditional move instructions.
5. **Cache Hierarchy and Memory Latency**
   - Sizes, associativity, line sizes, and hit/miss latencies of L1/L2/L3 caches.  The compiler can improve locality through loop tiling, prefetch insertion, and data‑layout transformations.
6. **Register File Architecture**
   - Number of general‑purpose registers, availability of special registers, and register‑renaming policies.  This determines the aggressiveness of register allocation and spilling strategies.
7. **Alignment and Address‑Generation Constraints**
   - Any restrictions on instruction or data alignment required to achieve optimal access (e.g., vector load alignment).  The compiler must emit appropriate padding or alignment directives.
8. **Exception and Interrupt Handling Latency**
   - How quickly the processor can service traps or interrupts, which may affect the placement of *volatile* instructions when real‑time guarantees are needed.

While none of these details alter the **functional correctness** of the generated binary (the ISA guarantees that any correct sequence of ISA‑level instructions will behave according to its spec), they are essential for the compiler to **optimize** the program for the particular microarchitectural environment.  In an exam answer, the emphasis is that the compiler must know any micro‑architectural characteristic that influences *timing* or *resource contention* in order to schedule, allocate registers, and transform code without violating the ISA contract.

---

*The answer above provides a concise definition of the two levels, outlines their relationship, and enumerates the concrete microarchitectural information a compiler must consider to produce correct and performant code.*