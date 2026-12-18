# Microarchitecture vs. ISA

## Difference Between Microarchitecture Level and ISA Level

The **Instruction Set Architecture (ISA)** and the **microarchitecture** occupy distinct, successive layers in the transformation (abstraction) hierarchy of a computer system. The distinction is fundamental to how computers are designed, built, and programmed.

### ISA Level

The **ISA** is the *visible interface* between software and hardware — the programmer's contract with the machine. It defines:

- **The instruction set**: the complete catalogue of operations (load, store, add, branch, etc.) that a program is permitted to invoke, together with their *semantic* behaviour (what each instruction *means*).
- **Registers visible to the programmer**: general-purpose registers, condition-code registers, special-purpose registers (e.g., PC, stack pointer), and their *number* and *bit-width*.
- **Data types and addressing modes**: the sizes of integer and floating-point types, the formats of memory addresses, and how effective addresses are computed.
- **Memory model and exception handling**: the memory consistency model (e.g., sequential consistency), interrupt and exception vectors, and the precise architectural state transitions on faults.
- **I/O model**: how device communication is exposed (memory-mapped vs. isolated I/O, port addresses).

Two processors that implement the same ISA (e.g., two different Intel Core i7 chips) are *binary compatible*: a program compiled for one runs on the other without modification. The ISA is *abstract* — it says nothing about how fast instructions execute, how many pipeline stages exist, or whether branching is predicted.

### Microarchitecture Level

The **microarchitecture** (also called *computer organization* or *implementation*) is the *concrete realisation* of a given ISA. It determines *how* the ISA is physically implemented in silicon. Different microarchitectures can implement the same ISA while exhibiting radically different performance characteristics:

- **Pipeline structure**: number of stages, presence of super-scalar execution (multiple instructions issued per cycle), out-of-order execution, and speculative execution.
- **Cache hierarchy**: number of cache levels, associativity, line size, replacement policy, and whether instruction and data caches are separated (Harvard) or unified (Von Neumann).
- **Branch prediction**: static vs. dynamic prediction strategies (bimodal, GShare, TAGE), branch target buffers, and mis-speculation recovery mechanism.
- **Execution units**: number and type of ALUs, FPUs, multiply-accumulate units, and their latencies.
- **Memory subsystem**: store buffers, load-store queues, page-table-translation lookaside buffers (TLBs), and memory-aliasing checks.
- **Power and area constraints**: transistor budget, clock frequency limits, voltage/frequency scaling.

The microarchitecture is *invisible* to the programmer in the sense that it must preserve the ISA's contract: every instruction must produce the same architectural state as if it had been executed sequentially and in order. However, the microarchitecture may reorder, speculatively execute, or parallelise instructions internally as long as the *precise architectural state* (the ISA-visible register and memory state at each branch point or exception) is maintained.

### Summary of the Distinction

| Property | ISA | Microarchitecture |
|---|---|---|
| Role | Software–hardware boundary | Physical implementation |
| Visibility | Programmer-visible | Programmer-invisible (must be transparent) |
| Stability | Relatively stable across generations | Changes frequently within the same ISA |
| Determines | *What* the machine does | *How* the machine does it |
| Binary compatibility | Required across implementations | Free to change |

The ISA is a **logical specification**; the microarchitecture is an **engineering realisation**. The transformation hierarchy flows from high-level language → assembler (maps to ISA) → microarchitecture (realises the ISA) → logic design → gates → silicon.

---

## What the Compiler Needs to Know About the Microarchitecture

A compiler's primary job is to translate a high-level program into correct machine code that conforms to the ISA. *Correctness* — producing the same result as a sequential, in-order ISA execution — is guaranteed solely by obeying the ISA. The ISA itself imposes no constraints on microarchitectural details. Nevertheless, a compiler *does* need certain microarchitectural information to produce code that runs *efficiently*. The essential categories are:

### 1. Instruction Latencies and Throughports

The compiler needs to know the **latency** (number of cycles until the result is available) and **throughput** (how many instructions of that type can be issued per cycle) of each microarchitectural execution unit. This enables:

- **Instruction scheduling** (software pipelining, list scheduling) to maximise instruction-level parallelism (ILP) by keeping execution units busy and minimising pipeline stalls.
- **Critical-path analysis** to minimise the depth of dependency chains in the generated code.

*Example*: On an out-of-order Core i7 with 3-cycle load latency but 6 throughput slots per cycle, the compiler may emit loads early (even across potential dependency boundaries) and rely on the hardware to reorder them, whereas on a simple in-order MIPS pipelined core the compiler must insert explicit nop slots or reorder instructions to avoid pipeline bubbles.

### 2. Register File Size

The compiler needs the **number of architecturally visible registers** (an ISA property, but one tightly coupled to microarchitectural design) to perform **register allocation**. If the register file is small (e.g., 16 registers), the compiler must perform more register spilling to the stack. If it is large (e.g., 32 or 64 on ARMv8-A / x86-64), more live variables can be kept in registers, reducing memory traffic.

Some microarchitectures also expose **named registers** (e.g., RISC-V's integer registers vs. vector registers), and the compiler must know which registers are available for which instruction classes.

### 3. Memory Hierarchy Parameters

The compiler needs knowledge of the **cache hierarchy** to optimise memory access patterns:

- **Cache line size**: enables the compiler to arrange data structures to avoid false sharing and to use prefetch instructions aligned to cache lines.
- **Cache associativity and set size**: influences conflict-miss avoidance (e.g., loop tiling to stay within a set-associative cache).
- **TLB size and page size**: affects address translation overhead; the compiler may emit instructions to preload the TLB or arrange data on page boundaries.
- **Presence of software prefetch hints**: some architectures (e.g., x86 `PREFETCH`, ARM `PLD`) provide explicit prefetch instructions; the compiler inserts them based on the memory subsystem's characteristics.

### 4. Branch Prediction and Branch Characteristics

The compiler needs to know the **branch prediction strategy** and its implications:

- On a **static branch predictor** (e.g., "taken = backward, not taken = forward"), the compiler can lay out basic blocks to exploit the bias (e.g., place the likely path fall-through).
- On a **dynamic predictor**, the compiler may still benefit from knowing the predictor's structure (e.g., GShare history length) to arrange loop and branch patterns for better prediction accuracy.
- **Branch target buffer (BTB) size**: a small BTB leads to mis-speculation on loops with many targets; the compiler may unroll loops or add synthetic branch instructions to reduce BTB pressure.
- **Cost of misprediction**: determines how aggressively the compiler should try to eliminate branches (e.g., using conditional move / branchless code).

### 5. Pipeline Structure and Hazard Information

The compiler needs to understand the **pipeline hazards** of the target microarchitecture:

- **Load-use hazards**: on a classic 5-stage MIPS pipeline, a load followed by its use in the next instruction requires a 1-cycle stall (or a forwarding-compatible reordering). The compiler schedules to avoid or eliminate these stalls.
- **Structural hazards**: if an instruction class competes for a shared functional unit, the compiler must space out such instructions.
- **Control hazards**: the depth of the pipeline determines the penalty of a branch misprediction; deeper pipelines benefit more from branch prediction or branchless code.

### 6. Instruction Encoding and Opcode Details

The compiler must know the **microarchitectural encoding** of each instruction:

- **Opcode lengths and operand formats**: e.g., x86 is variable-length (1–15 bytes per instruction), so the compiler's instruction selector and emitter must produce correctly-sized encodings for the target encoding format. This also affects instruction cache performance.
- **Instruction cache (I-cache) line size**: influences code layout (function ordering, hot/cold partitioning of basic blocks, padding).

### 7. Calling Convention and ABI Details (Microarchitectural Extensions)

While the calling convention is formally part of the **ABI** (Application Binary Interface), which extends the ISA, its specifics are often determined by microarchitectural considerations:

- **Which registers are caller-saved vs. callee-saved**: influenced by the register file size and the expected call graph patterns.
- **Argument passing registers**: some architectures pass arguments in registers (e.g., x86-64 System V: RDI, RSI, RDX, RCX, R8, R9) while others use the stack. The compiler must know which registers are dedicated for this purpose.

### What the Compiler Does *Not* Need to Know

Crucially, the compiler does **not** need to know (and should **not** need to know):

- The exact number of pipeline stages.
- Whether the microarchitecture executes out of order.
- The cache associativity, replacement policy, or write policy (read-only code does not need to know these for correctness).
- The presence of speculative execution or branch prediction.
- The number of execution units or their internal allocation.

These details are internal to the hardware implementation. If a compiler must know them to produce correct code, the microarchitecture is violating the ISA contract — which is a design fault.

---

## Summary

The **ISA** defines *what* a program does — the abstract interface that guarantees software portability and correctness. The **microarchitecture** defines *how* that interface is physically realised — the engineering choices that determine performance, power, and cost.

The compiler needs microarchitectural knowledge — instruction latencies, pipeline hazard structure, cache parameters, and branch prediction behaviour — solely for **optimisation**: generating code that fully utilises the target's resources, minimises stalls, and reduces memory traffic. Correctness is determined entirely by the ISA. The compiler should be able to generate correct (if unoptimised) code from ISA knowledge alone; microarchitectural information elevates that code from *correct* to *fast*.
