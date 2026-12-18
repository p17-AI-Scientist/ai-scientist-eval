

# Answer to Question 1

**Given:** A 32-bit hexadecimal number $0\text{CAFE2B3A}_{16}$ (`0xCAFE2B3A`).

**Reasoning:**
Endianness defines the byte-ordering convention used when a multi-byte integer is stored in memory. 
- In **big-endian** format, the most significant byte (MSB) is stored at the lowest memory address.
- In **little-endian** format, the least significant byte (LSB) is stored at the lowest memory address.

The value `0xCAFE2B3A` consists of four bytes. In standard positional notation (big-endian order), the bytes are arranged from most significant to least significant as:
- $B_3$ (MSB) = $\text{0xCA}$
- $B_2$ = $\text{0xFE}$
- $B_1$ = $\text{0x2B}$
- $B_0$ (LSB) = $\text{0x3A}$

In a **little-endian** system, memory addresses start at $0$ and increment upward. The LSB is placed at address $0$, the next byte at address $1$, the next at address $2$, and the MSB at address $3$. Consequently, the byte sequence in memory is reversed compared to standard big-endian notation.

**Little-Endian Memory Layout (Addresses 0 to 3):**
- **Address 0 (Low):** $\text{0x3A}$ $\rightarrow$ Binary: `0011 1010`
- **Address 1:** $\text{0x2B}$ $\rightarrow$ Binary: `0010 1011`
- **Address 2:** $\text{0xFE}$ $\rightarrow$ Binary: `1111 1110`
- **Address 3 (High):** $\text{0xCA}$ $\rightarrow$ Binary: `1100 1010`

**Final Representation:**
| Byte Index | Memory Address | Hexadecimal Value | Binary Value |
|:----------:|:--------------:|:-----------------:|:------------:|
| 0 (Low)    | 0              | `0x3A`            | `00111010`   |
| 1          | 1              | `0x2B`            | `00101011`   |
| 2          | 2              | `0xFE`            | `11111110`   |
| 3 (High)   | 3              | `0xCA`            | `11001010`   |

Thus, the little-endian representation places byte `0x3A` at the lowest address, followed sequentially by `0x2B`, `0xFE`, and `0xCA` at the highest address.