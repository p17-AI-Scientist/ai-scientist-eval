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

# Question 1 – Big vs Little Endian

**Given 32‑bit hexadecimal value:** `0xcafe2b3a`

### 1. Big‑endian byte layout (for reference)
| Byte (big‑endian) | Hex | Binary |
|-------------------|-----|--------|
| 3 (most significant) | 0xca | 11001010 |
| 2 | 0xfe | 11111110 |
| 1 | 0x2b | 00101011 |
| 0 (least significant) | 0x3a | 00111010 |

### 2. Little‑endian representation
In little‑endian the **least‑significant byte is stored at the lowest address** (byte 0).  The byte order is therefore reversed compared with big‑endian.

| **Byte number** (address) | **Hex value** | **Binary** |
|----------------------------|--------------|------------|
| 0 – low address            | `0x3a` | `00111010` |
| 1                          | `0x2b` | `00101011` |
| 2                          | `0xfe` | `11111110` |
| 3 – high address           | `0xca` | `11001010` |

Hence the byte sequence in memory (from low to high address) is:
```
0x3a 0x2b 0xfe 0xca
```
If we write the 32‑bit word in the usual most‑significant‑to‑least‑significant order **after** the reversal, it appears as:
```
0x3a2bfe ca   (i.e., the bytes 3a 2b fe ca)
```
---
**Reasoning:**
1. Split the original 32‑bit value into its four constituent bytes (most‑significant first): `ca fe 2b 3a`.
2. Little‑endian stores these bytes in reverse order, so the byte at address 0 is `3a`, then `2b`, then `fe`, and finally `ca` at the highest address.
3. The binary form of each byte is shown to make the representation explicit.

This satisfies the requirement to “clearly mark the bytes and number them from low (0) to high (3)”.
