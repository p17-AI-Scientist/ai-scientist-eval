

## Solution to Question 1

### Reasoning

1.  **Byte Decomposition:**
    The given 32-bit hexadecimal number is `0xcafe2b3a`. We decompose this value into four 8-bit bytes based on their significance:
    *   Most Significant Byte (MSB): `0xCA`
    *   Next Byte: `0xFE`
    *   Next Byte: `0x2B`
    *   Least Significant Byte (LSB): `0x3A`

2.  **Little Endian Definition:**
    In a **Little Endian** architecture, the least significant byte of a word is stored at the lowest memory address, and the most significant byte is stored at the highest memory address. The bytes are arranged in memory in ascending order of significance (LSB $\rightarrow$ MSB).

3.  **Address Mapping:**
    Based on the definition above, the bytes are mapped to memory addresses as follows:
    *   **Byte 0 (Low Address):** `0x3A` (LSB)
    *   **Byte 1:** `0x2B`
    *   **Byte 2:** `0xFE`
    *   **Byte 3 (High Address):** `0xCA` (MSB)

### Representation

The hexadecimal and binary representation of the number in little endian format, with bytes numbered from low (0) to high (3), is:

| Byte Index | Hexadecimal Representation | Binary Representation |
| :--- | :--- | :--- |
| **0 (Low)** | `0x3A` | `0011 1010` |
| **1** | `0x2B` | `0010 1011` |
| **2** | `0xFE` | `1111 1110` |
| **3 (High)** | `0xCA` | `1100 1010` |

**Final Sequence (Low to High):** `3A 2B FE CA`