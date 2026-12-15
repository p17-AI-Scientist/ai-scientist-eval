# Question B – Polymorphism Techniques (4 pts)

Below are four classic techniques that malware authors use to mutate the binary code while preserving the original semantics.  
For each technique a short code fragment (C‑like pseudocode or inline assembly) illustrates how the transformation looks in practice.  

---  

## 1. Register (or operand) substitution  

**Idea.**  
The same logical operation can be performed with many different registers or temporary variables. By randomly choosing a different set for each build, the byte‑pattern of the instruction stream changes while the data‑flow stays identical.

**Why it works.**  
The CPU’s instruction set is *orthogonal*: any general‑purpose register can hold an operand unless the instruction has an implicit register (e.g. `eax` for `mul`). Substituting registers does not affect the result as long as the register’s live‑range is respected.

**Example (x86 inline assembly)**  

```c
/* Original version */
void encrypt(uint8_t *buf, size_t len, uint8_t key)
{
    __asm__ volatile (
        "xor %%al, %%al            \n\t"   // clear AL
        "1:                        \n\t"
        "xor %%al, (%%rsi)         \n\t"   // XOR byte with key
        "inc %%rsi                 \n\t"
        "dec %%rcx                 \n\t"
        "jnz 1b"
        : : "c"(len), "S"(buf), "a"(key) : "memory"
    );
}

/* Polymorphic variant – registers shuffled */
void encrypt(uint8_t *buf, size_t len, uint8_t key)
{
    __asm__ volatile (
        "xor %%r8b, %%r8b          \n\t"   // clear R8B
        "2:                        \n\t"
        "xor %%r8b, (%%rdx)        \n\t"   // use RDX as pointer, R8B as key
        "inc %%rdx                 \n\t"
        "dec %%rcx                 \n\t"
        "jnz 2b"
        : : "c"(len), "d"(buf), "r"(key) : "memory", "r8"
    );
}
```

*The functional behaviour (byte‑wise XOR) is unchanged; only the registers (`rax`/`rsi` → `r8b`/`rdx`) differ, producing a completely different opcode sequence.*

---  

## 2. Instruction reordering (commutative / independent instructions)

**Idea.**  
When two instructions do not depend on each other (e.g., they operate on different registers or on the same register but are mathematically commutative), they may be swapped. This yields a new instruction ordering without changing the program state.

**Why it works.**  
The CPU executes instructions sequentially, but the final state after a *set* of independent operations is order‑independent. Compilers already perform such optimisations; malware can deliberately randomise the order for polymorphism.

**Example (C with equivalent assembly)**  

```c
/* Original */
void payload(void)
{
    __asm__ volatile (
        "xor    %eax, %eax       \n\t"   // clear EAX
        "xor    %ebx, %ebx       \n\t"   // clear EBX
        "inc    %eax             \n\t"   // EAX = 1
        "inc    %ebx             \n\t"   // EBX = 1
    );
}

/* Polymorphic variant – swapped independent clears */
void payload(void)
{
    __asm__ volatile (
        "xor    %ebx, %ebx       \n\t"   // clear EBX first
        "xor    %eax, %eax       \n\t"   // then clear EAX
        "inc    %ebx             \n\t"   // EBX = 1
        "inc    %eax             \n\t"   // EAX = 1
    );
}
```

*Both snippets leave `EAX = EBX = 1`. The order of the two `xor` instructions is interchangeable, producing a different binary layout.*

---  

## 3. Insertion of opaque (dead) code  

**Idea.**  
Add statements that have **no side‑effects** (or whose effect is cancelled later) but are computationally valid. Because the compiler or the runtime does not optimise them away in a packed binary, they become part of the final executable, increasing entropy.

**Why it works.**  
An *opaque predicate* is a condition whose outcome is known at compile‑time (e.g., `if (12345 == 12345)`). The branch may contain arbitrary junk instructions; the true path is always taken, so program semantics stay intact.

**Example (C)**  

```c
void clean_up(void)
{
    /* Opaque predicate – always true */
    if (0x5A5A5A5A == 0x5A5A5A5A) {
        /* Garbage block – never used */
        asm volatile (
            "push   %rax            \n\t"
            "sub    $0x13, %rax    \n\t"
            "xor    %rdx, %rdx     \n\t"
            "pop    %rax            \n\t"
        );
    }

    /* Real work */
    close_handles();
}
```

*The dummy block does not affect `close_handles()`. Each polymorphic build can generate a different set of junk instructions, altering the binary without changing functional behaviour.*

---  

## 4. Control‑flow flattening (dispatch‑loop transformation)

**Idea.**  
Replace a straight‑line or conventional branch structure with a *dispatcher* (virtualized) loop that selects the next block via an index table. The original basic blocks are unchanged, but their order in the file and the way they are reached vary each generation.

**Why it works.**  
The program’s logical flow is preserved because the dispatcher reproduces the original control‑flow graph through an explicit state variable. Since the order of blocks in the file is no longer tied to execution order, the binary layout can be arbitrarily shuffled.

**Example (simplified C pseudo‑virtual machine)**  

```c
/* Original straight‑line code */
void check(void)
{
    if (recv_data() == 0)   die();
    encrypt_buf();
    send_result();
}

/* Flattened polymorphic version */
enum {B_START=0, B_CHECK, B_DIE, B_ENC, B_SEND, B_END};

void check(void)
{
    int state = B_START;
    while (state != B_END) {
        switch (state) {
        case B_START:
            state = B_CHECK;               // fall‑through emulation
            break;
        case B_CHECK:
            if (recv_data() == 0) state = B_DIE;
            else                    state = B_ENC;
            break;
        case B_DIE:
            die();
            state = B_END;
            break;
        case B_ENC:
            encrypt_buf();
            state = B_SEND;
            break;
        case B_SEND:
            send_result();
            state = B_END;
            break;
        }
    }
}
```

*The functional order (`recv → encrypt → send`) is encoded in the `state` transitions, not in the physical layout of the blocks. A polymorphic engine can randomly permute the `case` bodies, insert dummy states, or change the numeric identifiers, all while preserving the same observable behaviour.*

---  

### Summary  

| Technique | What changes | How functionality is kept |
|-----------|--------------|---------------------------|
| Register substitution | Operand registers (opcode bytes) | Registers are interchangeable; live‑range analysis guarantees equivalence |
| Instruction reordering | Order of independent instructions | Commutative or data‑independent operations give identical final state |
| Opaque (dead) code insertion | Extra instructions inside always‑true predicates | The predicates are known at compile‑time; added code has no observable effect |
| Control‑flow flattening | Layout of basic blocks & branch logic | A dispatcher variable reproduces the original CFG; block order becomes irrelevant |

These four transformations are widely employed in polymorphic and metamorphic malware to thwart signature‑based detection while guaranteeing that the payload’s intended functionality is unchanged.
