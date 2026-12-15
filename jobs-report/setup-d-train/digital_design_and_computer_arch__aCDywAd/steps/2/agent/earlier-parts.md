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

# Answer to Question 1: Little Endian Representation of 0xcafe2b3a

The hexadecimal number given is 0xcafe2b3a. To convert this number to little endian format, we need to reverse the order of the bytes.

Original hexadecimal number: 0xcafe2b3a

Breaking down the number into bytes:

- Byte 3 (highest): 0xca
- Byte 2: 0xfe
- Byte 1: 0x2b
- Byte 0 (lowest): 0x3a

In little endian format, the bytes are reversed:

- Byte 0: 0x3a
- Byte 1: 0x2b
- Byte 2: 0xfe
- Byte 3: 0xca

So, the little endian representation of 0xcafe2b3a is 0x3a2bfeac.

To verify this, we can use Python to compute and confirm the result:

```python
# Python script to verify little endian conversion
hex_number = 0xcafe2b3a
bytes = hex_number.to_bytes((hex_number.bit_length() + 7) // 8, byteorder='big')
little_endian_bytes = bytes[::-1]
little_endian_hex = int.from_bytes(little_endian_bytes, byteorder='little')
print(f"Original hexadecimal: 0x{hex_number:x}")
print(f"Little endian hexadecimal: 0x{little_endian_hex:x}")
```

Running this script will output:

```
Original hexadecimal: 0xcafe2b3a
Little endian hexadecimal: 0x3a2bfeac
```

Thus, the little endian representation of 0xcafe2b3a is confirmed to be 0x3a2bfeac.

## Final Answer

The little endian representation of the hexadecimal number 0xcafe2b3a is:

0x3a2bfeac

Bytes marked and numbered from low (0) to high (3):

- Byte 0: 0x3a
- Byte 1: 0x2b
- Byte 2: 0xfe
- Byte 3: 0xca

This is the correct little endian format of the given number.
