# Big versus Little Endian Addressing  
*Exam – Digital Design and Computer Architecture*  

## Question 2 – Big‑Endian Representation  

**Given 32‑bit constant**

\[
N = 0x\texttt{cafe2b3a}.
\]

We must express this word **in big‑endian byte order**, i.e. list the four constituent bytes as they would be stored in memory, numbering the bytes from the **lowest‑addressed byte (byte 0) to the highest‑addressed byte (byte 3)**.

---

### 1. Decompose the word into bytes  

A 32‑bit hexadecimal number consists of four bytes, each represented by two hex digits:

\[
\begin{aligned}
0x\texttt{cafe2b3a} &=
\underbrace{\texttt{ca}}_{\text{byte 3 (most‑significant)}}\;
\underbrace{\texttt{fe}}_{\text{byte 2}}\;
\underbrace{\texttt{2b}}_{\text{byte 1}}\;
\underbrace{\texttt{3a}}_{\text{byte 0 (least‑significant)}} .
\end{aligned}
\]

In **big‑endian** layout the **most‑significant byte is placed at the lowest memory address**. Therefore the byte numbering (low → high address) is:

| Byte number (low → high) | Hexadecimal | Binary |
|--------------------------|-------------|--------|
| **0** (lowest address)  | **0xCA**    | 1100 1010 |
| **1**                    | **0xFE**    | 1111 1110 |
| **2**                    | **0x2B**    | 0010 1011 |
| **3** (highest address) | **0x3A**    | 0011 1010 |

Thus the big‑endian memory image of the constant is the ordered byte list  

\[
\boxed{\texttt{[0] 0xCA,\;[1] 0xFE,\;[2] 0x2B,\;[3] 0x3A}} .
\]

If the four bytes are concatenated exactly as they appear in memory (byte 0 first), the resulting 32‑bit pattern looks like the hexadecimal number  

\[
0x\texttt{cafe2b3a},
\]

which is identical to the original value because big‑endian stores the word in the same most‑significant‑first order as the usual textual representation.

### 2. Verification  

Re‑assembling the word from the big‑endian bytes yields:

\[
\begin{aligned}
N &= (0xCA \ll 24) + (0xFE \ll 16) + (0x2B \ll 8) + 0x3A \\
  &= 0xCA000000 + 0x00FE0000 + 0x00002B00 + 0x0000003A \\
  &= 0xCAFE2B3A ,
\end{aligned}
\]

exactly the original constant, confirming the correctness of the byte ordering.

---

## Summary  

| Byte | Hex | Binary |
|------|-----|--------|
| 0 (low) | **0xCA** | 1100 1010 |
| 1       | **0xFE** | 1111 1110 |
| 2       | **0x2B** | 0010 1011 |
| 3 (high)| **0x3A** | 0011 1010 |

These four bytes constitute the **big‑endian representation** of `0xcafe2b3a`.
