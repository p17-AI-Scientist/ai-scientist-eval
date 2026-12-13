# Question A – Microarchitecture vs. ISA (10 points)

**Microarchitecture vs. ISA in the transformation hierarchy**

| Level | Definition | What it abstracts | Typical entities |
|-------|------------|-------------------|------------------|
| **Instruction‑Set Architecture (ISA)** | The **interface** between software (programs, compilers, operating systems) and hardware. It specifies the programmer‑visible instruction set, register file, memory model, exception handling, and the binary encoding of each instruction. | Hides *how* an instruction is implemented; only its *behaviour* (functional semantics) and binary format are visible. | Assembly language, machine code, system‑call ABI, calling conventions. |
| **Microarchitecture** | The *implementation* of a given ISA in a concrete processor design. It describes the datapath, pipeline stages, functional units, caches, branch predictors, hazard‑detection logic, and timing (clock cycles, latencies). | Exposes *how* the ISA is realized: timing, resource constraints, parallelism, and side‑effects such as pipeline stalls. | Register renaming, reorder buffer, execution units, micro‑ops, pipeline depth, cache hierarchy. |

In the **transformation hierarchy** the compiler works primarily at the ISA level: it translates a high‑level language to a sequence of ISA‑level instructions that preserve the program’s semantics.  The microarchitecture is a lower‑level, *implementation* layer that the hardware designer chooses to realise the ISA.

---

### Information the compiler must know about the microarchitecture

Although the compiler’s *target* is the ISA, correct and efficient compilation requires several micro‑architectural facts:

1. **Instruction latency and throughput** – The number of cycles each ISA instruction takes to retire and how many can be issued per cycle. This information is needed for:
   - **Scheduling / instruction ordering** (e.g., software pipelining, loop unrolling) to avoid stalls.
   - **Choosing between alternative instruction sequences** (e.g., using a multiply‑accumulate versus separate multiply and add when the former is faster).
2. **Pipeline depth and hazard handling** – Knowledge of pipeline stages and the existence of forwarding, delay slots, or branch prediction influences:
   - **Insertion of NOPs or rearranging instructions** to eliminate data hazards.
   - **Branch‑target alignment or speculative execution strategies**.
3. **Register file properties** – Number of architect‑visible registers, any hidden rename registers, and register‑write latency. This guides:
   - **Register allocation** and spilling decisions.
4. **Cache hierarchy and memory‑access latency** – Size, line size, associativity, and miss‑penalty affect:
   - **Placement of prefetches**, **loop tiling**, and **data‑locality optimisations**.
5. **Available functional units** – Types (ALU, SIMD, vector, floating‑point) and their parallelism dictate:
   - **Instruction selection** (e.g., using SIMD instructions when vector units exist).
6. **Branch prediction / speculative execution characteristics** – Accuracy and cost of mispredictions inform:
   - **Branch‑prediction friendly code layout** and **if‑conversion**.
7. **Target‑specific calling conventions and ABI details** – Though formally part of the ISA, ABI conventions are often shaped by the underlying microarchitecture (e.g., which registers are caller‑saved vs. callee‑saved, stack‑pointer alignment).

In summary, the compiler needs *quantitative* micro‑architectural parameters (latencies, capacities, parallelism) to generate code that is **functionally correct** (respecting the ISA semantics) *and* **performance‑aware** (minimising stalls, exploiting parallel execution, and respecting resource limits).  Without this knowledge the generated binary may still execute correctly but could suffer severe inefficiencies or even violate architectural constraints such as register‑file limits.

---

*The answer provides a concise distinction between the two hierarchical levels and enumerates the essential micro‑architectural information a compiler must possess to compile a program correctly and efficiently.*