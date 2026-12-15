# Question A — Performance of ISA A Processor in MIPS

## Given

- **IPC** (Instructions Per Cycle) = 10
- **Clock frequency** $f$ = 500 MHz = $500 \times 10^6$ cycles / second

## Definition

The MIPS metric (Million Instructions Per Second) is defined as:

$$
\text{MIPS} = \frac{\text{Instruction Count}}{\text{Execution Time} \times 10^6}
$$

Since $\text{Execution Time} = \frac{\text{Clock Cycles}}{f} = \frac{\text{Instruction Count}}{\text{IPC}} \times \frac{1}{f}$, we can rewrite MIPS purely in terms of IPC and clock frequency:

$$
\text{MIPS} = \frac{\text{IPC} \times f}{10^6}
$$

Because $f$ is expressed in Hz (cycles per second) and we divide by $10^6$, the expression simplifies further when $f$ is given in **MHz** ($10^6$ Hz):

$$
\text{MIPS} = \text{IPC} \times f_{\text{MHz}}
$$

## Calculation

Substituting the given values for the ISA A processor:

$$
\text{MIPS}_A = 10 \times 500 = 5000
$$

## Answer

The performance of the processor implementing ISA A is **5000 MIPS**.
