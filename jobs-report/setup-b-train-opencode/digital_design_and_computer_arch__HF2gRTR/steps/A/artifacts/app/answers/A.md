# Solution to Question A

## Problem Statement

Processor **P1** has the following per-instruction cycle counts:

| Instruction type | CPI (cycles) |
|:---|:---|
| Load  | 10 |
| Store |  8 |
| Arithmetic | 4 |
| Branch | 4 |

Application **A** has the following instruction mix (percentage of all instructions):

| Instruction type | Fraction |
|:---|:---|
| Load    | 20% (0.20) |
| Store   | 20% (0.20) |
| Arithmetic | 50% (0.50) |
| Branch  | 10% (0.10) |

We are asked to compute the **average CPI** of application A on processor P1.

## Key Formula

The average CPI of a program on a given processor is the **weighted sum** of the CPI of each instruction type, where the weights are the fractions of total instructions of that type:

$$\text{CPI}_\text{avg} = \sum_{i} f_i \cdot \text{CPI}_i$$

where $f_i$ is the fraction of instruction type $i$ and $\text{CPI}_i$ is the CPI of instruction type $i$.

## Step-by-Step Calculation

We evaluate each term in the summation:

- **Load instructions:** $f_\text{load} = 0.20$, $\text{CPI}_\text{load} = 10$
  $$f_\text{load} \cdot \text{CPI}_\text{load} = 0.20 \times 10 = 2.0$$

- **Store instructions:** $f_\text{store} = 0.20$, $\text{CPI}_\text{store} = 8$
  $$f_\text{store} \cdot \text{CPI}_\text{store} = 0.20 \times 8 = 1.6$$

- **Arithmetic instructions:** $f_\text{arith} = 0.50$, $\text{CPI}_\text{arith} = 4$
  $$f_\text{arith} \cdot \text{CPI}_\text{arith} = 0.50 \times 4 = 2.0$$

- **Branch instructions:** $f_\text{branch} = 0.10$, $\text{CPI}_\text{branch} = 4$
  $$f_\text{branch} \cdot \text{CPI}_\text{branch} = 0.10 \times 4 = 0.4$$

Now we sum all the contributions:

$$\text{CPI}_\text{avg} = 2.0 + 1.6 + 2.0 + 0.4 = 6.0$$

## Verification

As a sanity check, the fractions sum to 1.0:

$$0.20 + 0.20 + 0.50 + 0.10 = 1.00$$

And the resulting CPI of 6.0 lies between the minimum per-instruction CPI (4) and the maximum (10), which is expected for a weighted average.

## Answer

$$\boxed{\text{CPI}_\text{avg} = 6.0}$$
