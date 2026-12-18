

# Question 2

**Reasoning:**
The given 32-bit hexadecimal number is `0xCAFE2B3A`. A 32-bit value consists of four bytes. Identifying them from most significant to least significant gives:
- Byte 3 (Most Significant Byte, MSB): `CA`
- Byte 2: `FE`
- Byte 1: `2B`
- Byte 0 (Least Significant Byte, LSB): `3A`

In **Big Endian** memory representation, the most significant byte is stored at the lowest memory address (address 0), and the bytes are laid out in memory in descending order of significance. This means the MSB `CA` goes to address 0, and the LSB `3A` goes to address 3.

**Answer:**
The hexadecimal and binary representations of the bytes, clearly marked and numbered from low address (0) to high address (3), are:

| Memory Address | Byte (Hex) | Byte (Binary) |
| :--- | :--- | :--- |
| **0 (Low)** | `CA` | `1100 1010` |
| **1** | `FE` | `1111 1110` |
| **2** | `2B` | `0010 1011` |
| **3 (High)** | `3A` | `0011 1010` |