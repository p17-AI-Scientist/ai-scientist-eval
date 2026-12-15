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

# Question A: Microarchitecture vs. ISA (10 points)

## Difference Between Microarchitecture Level and ISA Level

In the **transformation hierarchy** of computer system design (often illustrated as a series of levels from high-level software down to the physical hardware), the **ISA (Instruction Set Architecture)** and **microarchitecture** represent two distinct but closely related abstraction levels.

### ISA Level

The ISA (sometimes called the machine-language architecture) is the ** programmer-visible interface ** between software and hardware. It defines:

- **The set of instructions** the processor can execute (e.g., `ADD`, `SUB`, `LOAD`, `STORE`, `JMP` in MIPS, or their equivalents in x86/ARM/RISC-V).
- **The register file** that software can access (e.g., 32 general-purpose registers in MIPS, or the specific registers in an ARM/PowerPC ISA).
- **The memory addressing model** (e.g., byte-addressable memory, endianness, alignment requirements).
- **The exception/interrupt model** (what exceptions exist, how they are handled, the trap table layout).
- **Data types and operand formats** (integer width, floating-point format such as IEEE 754, instruction encoding formats).

From a formal perspective, the ISA is the **contract**: any implementation that adheres to the ISA must produce the same observable results for every valid program. Two processors can have completely different internal designs and still be compatible as long as they share the same ISA.

### Microarchitecture Level

The microarchitecture (sometimes called the computer organization or implementation level) is **how the ISA is realized in hardware**. It determines the internal structure and behavior of a processor that implements a given ISA. Information at this level includes:

- **Pipeline design**: whether the processor is single-cycle, multi-cycle, or pipelined (e.g., the classic 5-stage MIPS pipeline: IF, ID, EX, MEM, WB).
- **Number and type of execution units**: how many ALUs, multipliers, or floating-point units exist, and whether they can operate in parallel.
- **Cache hierarchy**: size, associativity, block size, and replacement policy of L1/L2 caches.
- **Branch prediction strategy**: static vs. dynamic prediction, predictor structures (e.g., bimodal, BTFNT, TAGE).
- **Out-of-order execution capabilities**: reservation stations, reorder buffer, register renaming.
- **Memory management unit (MMU)**: page table format, TLB organization.
- **Bus and interconnect structure**, clock frequency, and power characteristics.

### Key Distinction

The same ISA can be implemented by many different microarchitectures. For example, the MIPS ISA has been implemented in:

1. A simple **non-pipelined, single-cycle** processor.
2. A **5-stage pipelined** processor with hazard forwarding and stalling.
3. A **superscalar, out-of-order** processor with branch prediction and speculative execution.

All three produce identical results for every MIPS program (the same machine code runs correctly on each), but they differ dramatically in **performance**, **power consumption**, **area**, and **complexity**. The ISA ensures **binary compatibility**; the microarchitecture determines **how fast** that program runs.

---

## Information the Compiler Needs About Microarchitecture

Although compilers are primarily written against the **ISA** (to ensure binary compatibility), they must also know certain details about the **target microarchitecture** to generate efficient code. This is the basis for **microarchitecture-specific optimization**. Specifically, the compiler needs to know:

### 1. **Instruction Latencies and Throughput**

The compiler needs to know how many cycles each instruction takes to execute (**latency**) and how many cycles must pass before another instruction of the same type can be issued (**throughput/reciprocal throughput**). This information is critical for:

- **Instruction scheduling**: reordering instructions to avoid pipeline stalls and to keep execution units busy.
- **Loop unrolling and software pipelining**: determining how many iterations to unroll so that instructions from different iterations can overlap.
- **Critical path analysis**: identifying which instruction chains dictate the minimum execution time.

For example, if a `MULT` instruction has a latency of 10 cycles, the compiler should try to schedule independent instructions in between the multiply and its consumer.

### 2. **Pipeline Structure and Hazard Information**

The compiler must understand the processor's pipeline to avoid introducing unnecessary stalls:

- **Pipeline stages**: knowing the IF/ID/EX/MEM/WB structure (or deeper pipelines) tells the compiler which instructions can be scheduled adjacent to each other without hazard.
- **Forwarding (bypassing) paths**: if the microarchitecture supports forwarding from the EX/MEM or MEM/WB pipeline registers, the compiler knows it does not need to insert NOPs to resolve data hazards between consecutive instructions.
- **Structural hazards**: if the processor has only one load/store unit, the compiler should avoid issuing a load and a store in the same cycle.

### 3. **Cache Parameters**

Cache characteristics directly affect code layout and optimization strategies:

- **Cache size, associativity, and block (line) size**: these determine the likelihood of cache hits and misses, which influences:
  - **Loop blocking/tiling**: restructuring loops so that data fits in the cache.
  - **Code layout (basic block placement)**: arranging hot code paths contiguously to improve instruction cache (I-cache) performance.
  - **Data alignment**: ensuring critical data structures are aligned to cache line boundaries to avoid false sharing and cross-line accesses.
- **Prefetching support**: knowing whether the hardware prefetcher exists affects whether the compiler should insert explicit prefetch instructions.

### 4. **Branch Prediction and Control Hazards**

- **Branch prediction characteristics**: if the microarchitecture uses static prediction, simple dynamic prediction, or complex dynamic prediction, the compiler adjusts its strategy. For weak predictors, the compiler may:
  - Reverse conditional branches to favor the taken path.
  - Eliminate branches entirely where possible.
  - Avoid unpredictable branches in critical code paths.
- **Cost of branch misprediction**: the larger the penalty (deep pipeline + poor predictor), the more aggressively the compiler should eliminate branches or restructure control flow.

### 5. **Register File Size**

The number of **physical registers** (beyond the ISA-visible register file) affects:

- **Register allocation strategy**: processors with more registers (or support for register renaming) allow the compiler to be less aggressive about spilling to memory.
- **Variable residency**: knowing the total register count helps the compiler decide which variables to keep in registers across function calls or basic blocks.

### 6. **Superscalar and Out-of-Order Capabilities**

- **Issue width (parallelism degree)**: how many instructions can be issued per cycle? This determines the compiler's opportunity to exploit instruction-level parallelism (ILP) through scheduling.
- **Load/store unit availability**: whether loads and stores can execute in parallel with ALU operations.
- **Memory disambiguation support**: whether the hardware can resolve pointer aliasing at runtime (enabling the compiler to speculate that two pointers do not alias).

### 7. **Special Instructions and Their Performance**

Some microarchitectures provide **accelerated** or specialized instructions:

- Whether SIMD/vector units are available (and their widths: SSE, AVX, NEON, RISC-V V).
- Whether certain operations (e.g., integer multiply-accumulate, population count, byte-swapping) are implemented as single instructions or must be decomposed.
- The performance of hardware acceleration for floating-point, encryption, or compression operations.

### Summary

In essence, the compiler needs a **machine model** or **cost model** of the target microarchitecture. This model includes the pipeline topology, execution unit resources, cache hierarchy, branch prediction behavior, and instruction timings. Compilers use this information for **code scheduling**, **code layout**, **loop optimization**, **register allocation**, and **inlining decisions**—all aimed at minimizing the total execution time on the specific target processor while maintaining correctness according to the ISA.
