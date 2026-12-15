# Earlier parts of this exam question

This question has earlier parts, already answered. The parts below were judged relevant to the part you are answering now. Each gives that part's question and the answer that was submitted for it. The problem setup they establish applies to your part too. Earlier parts not shown were judged irrelevant; do not assume they did not exist.

## Earlier part 1

You are taking a written university "Digital Design and Computer Architecture" exam.

# Topic: Microarchitecture vs. ISA (I) (18 points)

## Question A (10 points)

Briefly explain the difference between the microarchitecture level and the ISA level in the transformation hierarchy. What information does the compiler need to know about the microarchitecture of the machine in order to compile a given program correctly?

## How to submit

Write your complete answer to `/app/answers/A.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 1

# Question A – Microarchitecture vs. ISA (10 points)

**Microarchitecture (µ‑architecture) level**

- Refers to *how* a particular **instruction set architecture (ISA)** is implemented inside a concrete processor.
- It describes the organization of the datapath, the pipeline structure, the size and hierarchy of the register file, the micro‑operations (µ‑ops) that realise each ISA instruction, the control logic, cache organization, branch‑prediction scheme, out‑of‑order engine, power‑gating, etc.
- In the transformation hierarchy the microarchitecture is the **implementation detail** that sits *below* the ISA: the same ISA can be realised by many different microarchitectures (e.g., in‑order scalar core, superscalar out‑of‑order core, VLIW, low‑power in‑order core, etc.).

**ISA (Instruction Set Architecture) level**

- Defines the *contract* between software and hardware: the set of visible instructions, registers, addressing modes, exception handling, privilege levels, and the binary encoding of each instruction.
- It is *stable* across many generations of a product line; programmers and compilers target the ISA, not a specific microarchitecture.
- In the hierarchy the ISA is the abstraction **above** the microarchitecture and **below** the higher‑level programming language definitions.

---

### Information the compiler needs about the microarchitecture

Even though the compiler targets the ISA, it must be aware of certain microarchitectural characteristics to generate efficient (and sometimes correct) code:

1. **Pipeline depth and latency** – knowledge of the number of stages and the latency of each instruction class (e.g., load‑use latency, integer ALU latency) enables the compiler to schedule instructions, insert NOPs or reorder independent operations to avoid stalls.
2. **Issue width / execution resources** – how many µ‑ops can be issued per cycle and which functional units are available (integer ALU, multiplier, SIMD units). The compiler uses this to perform *instruction scheduling* and *register allocation* that respects resource constraints.
3. **Branch prediction / control‑flow costs** – the penalty for mis‑predicted branches influences the compiler’s decision about loop unrolling, branch splitting, or inserting branch‑delay slots.
4. **Cache hierarchy and memory latency** – cache line size, associativity, and typical hit/miss latency guide the compiler’s *cache‑aware* optimisations such as blocking, prefetch insertion, and data layout decisions.
5. **Register file size and calling‑convention constraints** – the number of architectural registers determines spill/reload pressure; knowledge of any extra *renamer* or *physical* registers influences register‑allocation heuristics.
6. **Supported extensions / micro‑ops** – presence of SIMD/vector extensions (e.g., AVX, NEON) or specialised instructions (popcnt, CLZ) lets the compiler emit those instructions for appropriate source‑level constructs.
7. **Alignment and addressing restrictions** – some microarchitectures fault on misaligned accesses or have different penalties; the compiler may pad structures or generate aligned loads/stores.
8. **Power‑/thermal throttling behavior** – though less common in classic university exams, modern compilers can emit code that avoids sustained high‑frequency usage patterns if the target microarchitecture throttles under such loads.

In summary, the compiler must know **performance‑relevant microarchitectural details** (latencies, resource counts, cache characteristics, branch‑prediction behavior, register file size, and available extensions) in order to schedule, allocate registers, and select instructions that both respect the ISA’s correctness constraints and exploit the hardware for optimal execution.
