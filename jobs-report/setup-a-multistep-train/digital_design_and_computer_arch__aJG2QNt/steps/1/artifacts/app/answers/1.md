# Big versus Little Endian Addressing  
*Exam – Digital Design and Computer Architecture*  

## Problem  

We are given the 32‑bit hexadecimal constant  

\[
\text{N}=0x\texttt{cafe2b3a}.
\]

We have to express this constant **in little‑endian byte order**, i.e. list the four constituent bytes as they would be stored in memory, numbering the bytes from the lowest‑addressed byte (byte 0) to the highest‑addressed byte (byte 3).

---

## Solution  

### 1. Split the 32‑bit word into bytes (big‑endian view)

The hexadecimal notation groups bits in nibbles (4 bits). A 32‑bit word consists of **four bytes**, each represented by two hex‑digits:

\[
\begin{aligned}
0x\texttt{cafe2b3a}&=
\underbrace{\texttt{ca}}_{\text{byte 3 (most‑significant)}}\;
\underbrace{\texttt{fe}}_{\text{byte 2}} \;
\underbrace{\texttt{2b}}_{\text{byte 1}} \;
\underbrace{\texttt{3a}}_{\text{byte 0 (least‑significant)}}.
\end{aligned}
\]

Thus, in the *big‑endian* (network) view the bytes, from high to low address, are  

| Address (big‑endian) | Byte (hex) |
|----------------------|------------|
| byte 3               | 0xCA |
| byte 2               | 0xFE |
| byte 1               | 0x2B |
| byte 0               | 0x3A |

### 2. Reverse the order for little‑endian storage  

In a little‑endian system the **least‑significant byte is stored at the lowest memory address**. Consequently the byte order is the reverse of the big‑endian ordering:

| Byte number (low → high) | Address (little‑endian) | Byte (hex) | Byte (binary) |
|--------------------------|--------------------------|------------|----------------|
| **0**                    | lowest address           | **0x3A**   | 0011 1010 |
| **1**                    |                          | **0x2B**   | 0010 1011 |
| **2**                    |                          | **0xFE**   | 1111 1110 |
| **3**                    | highest address          | **0xCA**   | 1100 1010 |

Hence the 32‑bit value **in little‑endian byte order** is the sequence  

\[
\boxed{\texttt{[0] 0x3A,\;[1] 0x2B,\;[2] 0xFE,\;[3] 0xCA}}
\]

If we write the four bytes consecutively **as they appear in memory**, the 32‑bit pattern looks like the hexadecimal number  

\[
0x\texttt{3A2BFECA},
\]

but it must be understood that this is *not* a different numeric value; it is merely the memory representation of the original word `0xcafe2b3a` under little‑endian ordering.

### 3. Verification (optional)

The numeric value reconstructed from the little‑endian bytes is:

\[
\begin{aligned}
\text{N} &=
0x3A \;+\; (0x2B \ll 8) \;+\; (0xFE \ll 16) \;+\; (0xCA \ll 24) \\
&= 0x3A + 0x2B00 + 0xFE0000 + 0xCA000000 \\
&= 0xCAFE2B3A,
\end{aligned}
\]

which matches the original constant, confirming the correctness of the byte ordering.

---

## Answer Summary  

| Byte number | Hexadecimal | Binary |
|-------------|-------------|--------|
| **0** (low) | **0x3A**    | 0011 1010 |
| **1**       | **0x2B**    | 0010 1011 |
| **2**       | **0xFE**    | 1111 1110 |
| **3** (high)| **0xCA**    | 1100 1010 |

Thus, the little‑endian representation of `0xcafe2b3a` is the ordered byte list **0x3A, 0x2B, 0xFE, 0xCA** (bytes 0–3).
