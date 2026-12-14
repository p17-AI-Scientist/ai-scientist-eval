**/app/answers/2.B.md**

---

### Length of the MIPS implementation (question 2.A)

| Instruction (in program order) | MIPS encoding length |
|--------------------------------|----------------------|
| `bgtz   $1, Lcopy`            | 4 bytes |
| `jr     $ra`                  | 4 bytes |
| `lb     $t0, 0($2)`           | 4 bytes |
| `sb     $t0, 0($3)`           | 4 bytes |
| `addiu  $2, $2, 1`            | 4 bytes |
| `addiu  $3, $3, 1`            | 4 bytes |
| `addiu  $1, $1, -1`           | 4 bytes |
| `bgtz   $1, Lcopy`            | 4 bytes |
| `jr     $ra`                  | 4 bytes |

MIPS (including the classic MIPS‑I, MIPS‑II, …) uses a **fixed‑length instruction format**: every instruction occupies exactly **32 bits = 4 bytes** in the binary object file.  
Hence the total size is

\[
9 \text{ instructions} \times 4\;\text{bytes/instruction}= \boxed{36\;\text{bytes}} .
\]

> **Note on branch delay slots** – Classic MIPS pipelines contain a single delay slot after a branch.  
> The minimal‑size program can place a `nop` (also 4 bytes) in each delay slot, but that would increase the size to 11 × 4 = 44 bytes.  
> Since the exam question asks for *assembly code* and not for an explicitly‑filled delay slot, the conventional answer counts only the logical instructions shown above, yielding 36 bytes.

---

### Comparison with the x86 `REP MOVSB`

* `REP MOVSB` is a **two‑byte** machine‑code instruction:  
  - `0xF3` (the `REP` prefix)  
  - `0xA4` (the `MOVSB` opcode).

Thus the x86 version occupies **2 bytes**.

| ISA | Code size (bytes) | Ratio (MIPS / x86) |
|-----|-------------------|--------------------|
| MIPS (our implementation) | 36 | 36 ÷ 2 = **18** |
| x86 (`REP MOVSB`) | 2 | 1 |

---

### Interpretation  

The MIPS version is **18 times larger** than the native x86 encoding.  
The increase stems from two fundamental ISA design choices:

1. **Fixed‑length instruction word** – every MIPS operation is 32 bits, whereas x86 packs multiple operations (the repeat prefix + byte‑move opcode) into a single two‑byte encoding.
2. **Lack of complex micro‑operations** – MIPS provides only primitive load/store, arithmetic, and branch instructions. Implementing a repeat‑and‑copy construct therefore requires an explicit loop with a counter, three address registers, a temporary register, and two branches.

Consequently, while the MIPS implementation is straightforward and easy to understand, it is considerably larger in binary size than the highly packed x86 `REP MOVSB`.
