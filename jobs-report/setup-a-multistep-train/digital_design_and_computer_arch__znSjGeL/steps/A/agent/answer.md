# Question A – Microarchitecture vs. ISA (10 pts)

---

## 1.  Position in the transformation hierarchy  

| Level | What it describes | Example artefacts |
|------|-------------------|-------------------|
| **Algorithm** | High‑level intent (e.g. “multiply two matrices”) | Pseudocode, flow‑charts |
| **High‑level language** | Textual description that can be parsed by a compiler | C, Java, Python |
| ****Instruction Set Architecture (ISA)** | *Architectural* view of the machine – the contract between **software** and **hardware**. It defines the programmer‑visible resources and semantics. | • Opcode set (e.g. `ADD`, `LOAD`)<br>• Register file size and naming (e.g. `R0…R31`)<br>• Memory address space, byte‑ordering, alignment rules<br>• Exception/interrupt model, privilege levels<br>• Calling convention, system‑call interface |
| **Microarchitecture** | *Implementation* view – how a particular **processor design** realizes the ISA. It is concerned with the concrete data‑path, control‑path and timing. | • Pipeline depth, number of stages, hazard‑resolution logic<br>• Functional‑unit organization (ALUs, FPUs, SIMD units)<br>• Register‑renaming tables, reservation stations, reorder buffer<br>• Cache hierarchy (size, associativity, latency)<br>• Branch predictor, speculation mechanisms, out‑of‑order engine |
| **Logic / Gate level** | Physical realization of the microarchitecture (netlist, transistor layout) | • RTL → synthesis → standard‑cell netlist → layout |

Thus, **ISA** is a *stable* abstract interface that hides all implementation details, whereas **microarchitecture** is a *concrete* description that may vary from one chip to another while still presenting the same ISA.

---

## 2.  Information a compiler must know

### 2.1  For **correctness** (the *minimum* required)

A compiler **only** needs the ISA specification:

| Required ISA knowledge | Reason |
|------------------------|--------|
| **Opcode encodings** (binary representation) | To emit machine code that the decoder can recognise. |
| **Register set** (names, number, special purpose registers) | To allocate registers correctly and respect reserved registers. |
| **Memory model** (address size, alignment, endianness) | To generate correct load/store instructions and correct data layout. |
| **Exception/interrupt behaviour** (e.g., division‑by‑zero, privileged ops) | To insert necessary checks or trap handling code. |
| **Calling convention & ABI** (argument passing, stack layout, callee‑saved registers) | To produce interoperable object files and libraries. |
| **Instruction semantics** (what each instruction does, side‑effects) | To preserve the program’s functional behaviour. |

With these ISA details the compiler can translate a program into a *functionally equivalent* binary for any implementation of that ISA.

### 2.2  For **performance‑oriented code generation** (the *microarchitectural* knowledge that influences optimisation)

Although not required for functional correctness, modern compilers exploit microarchitectural characteristics to produce fast code. Typical pieces of micro‑architectural information that the compiler may query (often via target‑specific description files such as LLVM’s `.td` files or GCC’s `-march=` options) are:

| Microarchitectural property | Why the compiler cares |
|-----------------------------|------------------------|
| **Pipeline depth & latency** of each instruction (e.g., `ADD` = 1 cycle, `MUL` = 3 cycles) | To schedule instructions (instruction‑level parallelism) and avoid stalls. |
| **Issue width / superscalar factor** (how many ops can be issued per cycle) | To decide how aggressively to unroll loops or apply software pipelining. |
| **Functional‑unit availability** (number of integer ALUs, FPUs, SIMD lanes) | To balance the mix of generated instructions across available units. |
| **Branch predictor type and mis‑prediction penalty** | To place branch‑delay slots, reorder blocks, or apply profile‑guided optimisation. |
| **Cache hierarchy** (sizes, line size, latency, associativity) | To arrange data structures, apply blocking/tiling, and emit prefetch instructions. |
| **Memory‑ordering model** (e.g., relaxed vs. release‑acquire) | To insert the correct fences for multi‑threaded code. |
| **Register‑file size and renaming capacity** | To influence register allocation pressure and decide when to spill to memory. |
| **Special instructions** (e.g., vector extensions, hardware crypto) | To exploit available acceleration features. |
| **Alignment restrictions** (e.g., SIMD load requires 16‑byte alignment) | To emit padding or alignment directives. |

The compiler does **not** need to know the exact transistor‑level implementation; it only requires a *behavioural* model of the microarchitecture that predicts how long an instruction will take, which resources it uses, and what hazards may arise.

---

## 3.  Summary  

* The **ISA level** is an abstract contract that defines *what* operations exist, *how* they are encoded, and *what* architectural state they affect.  
* The **microarchitecture level** is a concrete design that decides *how* those operations are executed (pipeline organization, functional units, caches, etc.).  

For **correct compilation**, the compiler must know the full ISA description (instruction encodings, register set, memory model, ABI, and instruction semantics).  
For **high‑performance compilation**, it additionally needs a model of the target microarchitecture (latencies, issue width, cache characteristics, branch‑prediction behaviour, etc.) so that it can schedule, allocate registers, and transform code in a way that matches the underlying hardware’s execution capabilities.
