# Question 1 – Little‑endian representation of **0xCAFE2B3A**

The 32‑bit value is given in the usual (big‑endian) hexadecimal notation  

\[
0x\underline{CA}\,\underline{FE}\,\underline{2B}\,\underline{3A}
\]

where the most‑significant byte (MSB) is **CA** and the least‑significant byte (LSB) is **3A**.

---

## Little‑endian byte order

In a little‑endian system the **least‑significant byte is stored at the lowest memory address** (byte 0).  
Consequently the byte sequence is reversed:

| Byte number (address) | Hex value | Binary (8 bits) |
|-----------------------|----------|-----------------|
| **0** (lowest)        | `0x3A`   | `0011 1010` |
| **1**                 | `0x2B`   | `0010 1011` |
| **2**                 | `0xFE`   | `1111 1110` |
| **3** (highest)       | `0xCA`   | `1100 1010` |

Thus the 32‑bit word stored in memory (byte 0 … byte 3) is  

\[
\boxed{3A\;2B\;FE\;CA}_{\text{hex}}
\]

or, if one wishes to write the whole word as a little‑endian 32‑bit integer (most‑significant byte on the right),

\[
0x\underbrace{CA}_{\text{byte 3}}\;\underbrace{FE}_{\text{byte 2}}\;\underbrace{2B}_{\text{byte 1}}\;\underbrace{3A}_{\text{byte 0}}
\;\;\Longrightarrow\;\;
0x\underbrace{3A2BFECA}_{\text{little‑endian layout}}.
\]

---

### Reasoning recap
1. Identify the four constituent bytes of the big‑endian notation: **CA**, **FE**, **2B**, **3A**.  
2. Reverse their order because little‑endian stores the LSB first.  
3. Assign the reversed bytes to addresses 0 … 3 and optionally give the binary pattern of each byte for completeness.

The resulting byte sequence `3A 2B FE CA` is the correct little‑endian representation of the original 32‑bit value `0xCAFE2B3A`.
