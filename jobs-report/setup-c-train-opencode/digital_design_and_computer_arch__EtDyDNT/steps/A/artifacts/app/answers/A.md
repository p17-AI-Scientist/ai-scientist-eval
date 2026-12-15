# Question A: MIPS of the Processor Implementing ISA A

## Given

- Instructions per cycle (IPC) = 10
- Clock frequency = 500 MHz = 500 × 10⁶ cycles per second

## Formula

MIPS stands for **M**illions of **I**nstructions **P**er **S**econd. By definition:

$$\text{MIPS} = \frac{\text{Instructions per second}}{10^6}$$

The number of instructions executed per second is the product of instructions per cycle and cycles per second:

$$\text{Instructions per second} = \text{IPC} \times f_{\text{clock}}$$

## Calculation

Substituting the given values for ISA A:

$$\text{Instructions per second} = 10 \times (500 \times 10^6) = 5000 \times 10^6$$

$$\text{MIPS} = \frac{5000 \times 10^6}{10^6} = 5000$$

Alternatively, combining both steps into one:

$$\text{MIPS} = \text{IPC} \times f_{\text{clock (in MHz)}} = 10 \times 500 = 5000$$

## Answer

$$\boxed{5000 \text{ MIPS}}$$
