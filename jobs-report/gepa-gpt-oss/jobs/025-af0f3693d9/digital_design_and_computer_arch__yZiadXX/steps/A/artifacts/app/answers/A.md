# Question A (10 points)

**Difference between the microarchitecture level and the ISA level in the transformation hierarchy**

The *instruction‑set architecture* (ISA) is the abstract contract between software and hardware.  It specifies the set of machine instructions that a programmer (or a compiler) may invoke, together with:
- The logical behaviour of each instruction (e.g., addition, branch, load, store).
- The operand formats, register set, addressing modes, and exception semantics.
- The programmer‑visible state (architectural registers, program counter, condition codes, memory model).

The ISA is *stable* across many generations of a product line; it hides all physical implementation details.

The *microarchitecture* is a concrete implementation of that ISA.  It describes how the processor actually executes the ISA‑defined operations, including:
- Pipeline depth, functional‑unit organization, and execution latency.
- Cache hierarchy, branch predictor, out‑of‑order scheduler, and register‑renaming logic.
- Physical timing, power‑gating, and circuit‑level optimisations.
- Micro‑ops, control‑store encoding, and any instruction‑level parallelism mechanisms.

Thus the transformation hierarchy proceeds from a high‑level algorithm → **compiler** (produces ISA‑level machine code) → **microarchitecture** (realises that ISA in silicon).  The ISA is the *interface*; the microarchitecture is the *realisation*.

---

**Information the compiler needs about the microarchitecture**

To generate correct and efficient code, a compiler must be aware of certain microarchitectural characteristics, even though it ultimately emits only ISA‑level instructions.  The essential pieces of information are:

1. **Instruction latency and throughput** – Knowing how many cycles each ISA instruction takes (or how many can be issued per cycle) lets the compiler schedule dependent operations, reorder instructions, and decide on unrolling or software pipelining.
2. **Pipeline structure and hazards** – Details such as the number of pipeline stages, the presence of branch delay slots, and which hazards are resolved in hardware affect how the compiler inserts NOPs, reorders loads/stores, and performs branch prediction hints.
3. **Register file size and naming** – The number of architectural registers determines register allocation pressure; knowledge of any extra hidden registers (e.g., for SIMD) influences calling‑convention handling.
4. **Cache hierarchy and memory latency** – Cache line size, associativity, and typical hit/miss latencies guide loop‑blocking, prefetch insertion, and placement of data structures.
5. **Supported ISA extensions** – Microarchitectural extensions (e.g., SIMD, vector, cryptographic instructions) are exposed through the ISA, but the compiler must know whether the target chip implements them.
6. **Calling convention and ABI details** – Stack alignment, argument passing registers, and callee‑saved register sets are defined by the ABI, which reflects microarchitectural constraints.
7. **Exception and interrupt handling timing** – For real‑time or low‑latency code, the compiler may need to know how quickly the microarchitecture can service traps.

While the compiler does **not** need to know transistor‑level details, these microarchitectural properties are crucial for generating code that is both *functionally correct* (e.g., respecting latencies that could otherwise cause hazards) and *performance‑aware* on the target processor.

---

*In summary*, the ISA is the programmer‑visible functional specification, whereas the microarchitecture is the concrete, performance‑oriented implementation of that specification.  The compiler must be informed about instruction timings, pipeline behavior, register resources, memory hierarchy, and any optional ISA extensions that the microarchitecture provides in order to translate a program into correct, efficient machine code.
