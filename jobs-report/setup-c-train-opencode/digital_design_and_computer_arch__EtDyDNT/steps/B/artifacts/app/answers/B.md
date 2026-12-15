# Question B: MIPS of the Processor Implementing ISA B

## Given

- Instructions per cycle (IPC) = 2
- Clock frequency = 600 MHz = 600 × 10⁶ cycles per second

## Formula

MIPS stands for **M**illions of **I**nstructions **P**er **S**econd. By definition:

$$\text{MIPS} = \frac{\text{Instructions per second}}{10^6}$$

The number of instructions executed per second is the product of instructions per cycle and cycles per second:

$$\text{Instructions per second} = \text{IPC} \times f_{\text{clock}}$$

Combining both:

$$\text{MIPS} = \text{IPC} \times f_{\text{clock (in MHz)}}$$

## Calculation

Substituting the given values for ISA B:

$$\text{Instructions per second} = 2 \times (600 \times 10^6) = 1200 \times 10^6$$

$$\text{MIPS} = \frac{1200 \times 10^6}{10^6} = 1200$$

Alternatively, using the combined formula:

$$\text{MIPS} = 2 \times 600 = 1200$$

## Answer

$$\boxed{1200 \text{ MIPS}}$$
