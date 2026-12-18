## Big‑Endian Representation of `0xCAFE2B3A`

In a **big‑endian** system the **most‑significant byte** of a multi‑byte word is stored at the lowest memory address.  
Consequently, when we number the bytes from the **low** address ( 0 ) to the **high** address ( 3 ), the bytes appear in the order they are written in the hexadecimal literal.

| Byte number (address) | Hex value | Binary (8 bits) |
|-----------------------|-----------|-----------------|
| **0** (lowest address) | `CA` | `1100 1010` |
| **1**                  | `FE` | `1111 1110` |
| **2**                  | `2B` | `0010 1011` |
| **3** (highest address) | `3A` | `0011 1010` |

Hence the 32‑bit word `0xCAFE2B3A` laid out in **big‑endian** memory looks like

\[
\underbrace{0xCA}_{\text{byte 0}} \; \underbrace{0xFE}_{\text{byte 1}} \; \underbrace{0x2B}_{\text{byte 2}} \; \underbrace{0x3A}_{\text{byte 3}}
\]

or, in binary (grouped by bytes):

\[
\boxed{
\underbrace{11001010}_{\text{byte 0}} \;
\underbrace{11111110}_{\text{byte 1}} \;
\underbrace{00101011}_{\text{byte 2}} \;
\underbrace{00111010}_{\text{byte 3}}
}
\]

### Reasoning

1. **Definition of big‑endian** – the most‑significant byte occupies the lowest address.
2. The 32‑bit hexadecimal literal `0xCAFE2B3A` consists of four bytes, from most‑significant to least‑significant:  
   `CA` (bits 31‑24), `FE` (bits 23‑16), `2B` (bits 15‑8), `3A` (bits 7‑0).
3. Assigning these bytes to consecutive memory locations starting at address 0 gives the table above, satisfying the required numbering (0 → low, 3 → high).
