

# Solution to Question 2

## Reasoning

1.  **Byte Decomposition:**
    The given 32-bit hexadecimal number is `0xcafe2b3a`. The bytes, ordered from most significant to least significant, are:
    *   `0xCA` (Most Significant Byte)
    *   `0xFE`
    *   `0x2B`
    *   `0x3A` (Least Significant Byte)

2.  **Big Endian Definition:**
    In a **Big Endian** architecture, the most significant byte is stored at the lowest memory address. Consequently, the bytes are arranged in memory in the same order as they appear in the hexadecimal notation (MSB $\rightarrow$ LSB).

3.  **Address Mapping:**
    Based on the Big Endian convention:
    *   **Byte 0 (Low Address):** `0xCA` (MSB)
    *   **Byte 1:** `0xFE`
    *   **Byte 2:** `0x2B`
    *   **Byte 3 (High Address):** `0x3A` (LSB)

## Representation

The hexadecimal and binary representation of the number in big endian format, with bytes numbered from low (0) to high (3), is:

| Byte Index | Hexadecimal Representation | Binary Representation |
| :--- | :--- | :--- |
| **0 (Low)** | `0xCA` | `1100 1010` |
| **1** | `0xFE` | `1111 1110` |
| **2** | `0x2B` | `0010 1011` |
| **3 (High)** | `0x3A` | `0011 1010` |

**Final Sequence (Low to High):** `CA FE 2B 3A`