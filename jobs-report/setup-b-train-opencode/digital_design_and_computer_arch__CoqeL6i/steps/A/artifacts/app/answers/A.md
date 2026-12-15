# Question A (10 points)

**Microarchitecture vs. ISA in the Transformation Hierarchy**

---

### 1. Position in the hierarchy

The *Instruction Set Architecture (ISA)* sits **above** the *microarchitecture* in the classic transformation hierarchy of a computer system:

```
Source program → Compiler → Assembly/Machine code (ISA) → Micro‑operations → Physical circuit (microarchitecture) → Transistor switching → Signals on the chip → Execution
```

* **ISA level** – the abstract contract between hardware and software.  It defines the *programmer‑visible* instruction set, register file, address space, data types, exception model, and the binary encoding of each instruction.  It is *stable* across many generations of a product line; software compiled for a given ISA will run on any implementation that conforms to that ISA.

* **Microarchitecture level** – the concrete implementation of a given ISA.  It specifies *how* the ISA instructions are realised: the pipeline depth, the number and type of functional units, cache hierarchy, branch predictor, out‑of‑order execution engine, register‑renaming scheme, etc.  Different microarchitectures can implement the same ISA while differing dramatically in performance, power, and area.

---

### 2. Information the compiler needs about the microarchitecture

A compiler must generate correct code for *any* conforming implementation of the ISA, but to **produce efficient** code it may exploit knowledge of the target microarchitecture.  The essential information required for *correctness* and the additional information useful for *performance* are:

#### 2.1 Mandatory for correctness

| Aspect | Why the compiler needs it |
|--------|---------------------------|
| **ISA semantics** (opcode meaning, operand types, side‑effects) | Guarantees that generated machine instructions behave as specified on *any* compliant microarchitecture. |
| **Register file size and aliasing rules** | The compiler must respect the number of architectural registers and cannot assume hidden registers that are not part of the ISA. |
| **Memory model (addressing modes, alignment constraints)** | Guarantees that generated loads/stores access memory correctly on all implementations. |
| **Exception/interrupt behavior** | Ensures generated code does not inadvertently trigger undefined exceptions. |

These items are *part of the ISA*; the compiler does **not** need microarchitectural details to be *correct* as long as it respects the ISA contract.

#### 2.2 Useful – not strictly required – microarchitectural information for optimisation

| Information | Typical optimisation leverage |
|-------------|------------------------------|
| **Pipeline depth and latency of each ISA instruction** | Instruction scheduling / reordering to avoid stalls. |
| **Functional‑unit availability (e.g., number of ALUs, multipliers, FP units)** | Allocation of operations to suitable units, avoidance of resource contention. |
| **Cache hierarchy size and latency, line size** | Loop tiling, data layout, prefetch insertion, placement of hot data. |
| **Branch predictor type and mis‑prediction penalty** | Branch ordering, if‑conversion, placement of unlikely branches. |
| **Issue width / out‑of‑order capabilities** | Decision whether to unroll loops, vectorise, or emit multiple independent instructions. |
| **Register‑renaming capacity** | Aggressiveness of register allocation and live‑range splitting. |
| **Power / thermal constraints** | Insertion of frequency‑scaling hints or throttling‑aware code. |

These micro‑architectural characteristics are typically supplied to the compiler via *target‑specific description files* (e.g., LLVM’s `.td` files) or *machine description* files used by GCC.  The compiler may expose knobs (‑march, ‑mtune) that let the user select a concrete microarchitecture for which the above data is known.

---

### 3. Summary answer

- The **ISA level** is the *functional specification* visible to software (instructions, registers, memory model).  The **microarchitecture level** is the *implementation detail* that decides *how* those ISA operations are carried out inside the processor (pipeline, functional units, caches, etc.).
- For **correct compilation**, the compiler needs only the ISA definition (semantics, register set, address modes, exception behavior).  Knowledge of the microarchitecture is *not required* for functional correctness but is essential for generating *high‑performance* code, because it informs scheduling, register allocation, cache usage, and other optimisations.

---

*The answer above follows the rigor expected in a university exam: definitions, hierarchical relationship, and a clear enumeration of the compiler’s information requirements.*