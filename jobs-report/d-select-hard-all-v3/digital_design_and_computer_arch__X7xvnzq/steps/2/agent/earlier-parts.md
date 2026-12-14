# Earlier parts of this exam question

This question has earlier parts, already answered. The parts below were judged relevant to the part you are answering now. Each gives that part's question and the answer that was submitted for it. The problem setup they establish applies to your part too. Earlier parts not shown were judged irrelevant; do not assume they did not exist.

## Earlier part 1

You are taking a written university "Digital Design and Computer Architecture" exam.

# Topic: Big versus Little Endian Addressing (20 points)

## Problem context

Consider the 32-bit hexadecimal number 0xcafe2b3a.

## Question 1 (10 points)

What is the binary (or hexadecimal) representation of this number in little endian format? Please clearly mark the bytes and number them from low (0) to high (3).

## How to submit

Write your complete answer to `/app/answers/1.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 1

# Big versus Little Endian Addressing — Solution

## Given

The 32-bit hexadecimal number is **0xcafe2b3a**.

---

## Step 1: Decompose the number into individual bytes

A 32-bit (4-byte) hexadecimal number can be split into four 8-bit bytes. Reading from left to right in the hexadecimal literal, the bytes from **most significant** to **least significant** are:

| Byte position (value) | Hex | Binary |
|---|---|---|
| 0xCA (most significant) | `ca` | `1100 1010` |
| 0xFE | `fe` | `1111 1110` |
| 0x2B | `2b` | `0010 1011` |
| 0x3A (least significant) | `3a` | `0011 1010` |

In value notation:

$$0x\texttt{cafe2b3a} = \texttt{ca} \times 256^3 + \texttt{fe} \times 256^2 + \texttt{2b} \times 256^1 + \texttt{3a} \times 256^0$$

The four bytes, indexed by significance, are:

- **Byte 3** (MSB): `0xCA` = `11001010`
- **Byte 2**: `0xFE` = `11111110`
- **Byte 1**: `0x2B` = `00101011`
- **Byte 0** (LSB): `0x3A` = `00111010`

---

## Step 2: Endianness definition

- **Big-endian**: The most significant byte is stored at the **lowest** memory address. Byte order in memory (low address → high address) matches the visual order of the hex digits: `CA | FE | 2B | 3A`.
- **Little-endian**: The least significant byte is stored at the **lowest** memory address. The byte order in memory (low address → high address) is the **reverse** of the visual hex order: `3A | 2B | FE | CA`.

---

## Step 3: Little-endian representation

In **little-endian** format, byte index `0` (the lowest-address / least-significant byte) holds the LSB of the number, and byte index `3` (the highest-address / most-significant byte) holds the MSB.

The four bytes, numbered from low (0) to high (3) by memory address, are:

| Byte number (memory address offset) | Hex | Binary | Notes |
|---|---|---|---|
| **Byte 0** (lowest address) | `0x3A` | `00111010` | Least significant byte |
| **Byte 1** | `0x2B` | `00101011` | |
| **Byte 2** | `0xFE` | `11111110` | |
| **Byte 3** (highest address) | `0xCA` | `11001010` | Most significant byte |

### Memory layout (little-endian)

```
Address offset:    +0        +1        +2        +3
                   ↓         ↓         ↓         ↓
Little-endian:    0x3A      0x2B      0xFE      0xCA
                  00111010  00101011  11111110  11001010
```

### Complete little-endian representation

- **Hexadecimal**: `3A 2B FE CA` (read from lowest to highest address)
- **Binary**: `00111010 00101011 11111110 11001010` (read from lowest to highest address)

---

## Verification

Reconstructing the value from the little-endian byte ordering:

$$\texttt{3A} \times 256^0 + \texttt{2B} \times 256^1 + \texttt{FE} \times 256^2 + \texttt{CA} \times 256^3$$

$$= 0x3A + 0x2B00 + 0xFE0000 + 0xCA000000$$

$$= 0xCAFE2B3A \quad \checkmark$$

The reconstruction matches the original number, confirming the little-endian byte ordering is correct.
