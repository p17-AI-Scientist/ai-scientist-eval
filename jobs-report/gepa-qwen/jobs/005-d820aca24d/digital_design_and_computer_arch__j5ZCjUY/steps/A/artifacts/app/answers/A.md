# Performance Evaluation (II) — Solution to Question A

## Given Data

| Instruction Type | Fraction of All Instructions | CPI (Cycles per Instruction) |
|---|---|---|
| Load               | 20 % (0.20)              | 10                          |
| Store              | 20 % (0.20)              | 8                           |
| Arithmetic         | 50 % (0.50)              | 4                           |
| Branch             | 10 % (0.10)              | 4                           |

## Reasoning

The **CPI (Cycles Per Instruction)** of an application on a given processor is the **weighted average** of the cycle counts of each instruction type, where the weights are the fractions (i.e., the probabilities) that a randomly chosen instruction belongs to that type. Formally, if there are $n$ instruction classes and the $i$-th class has fraction $f_i$ and cycle count $C_i$, then

$$
\text{CPI} = \sum_{i=1}^{n} f_i \cdot C_i
$$

This follows directly from the definition: the total number of cycles executed by the application is $\sum_i N_i \cdot C_i$, where $N_i$ is the number of instructions of class $i$. The total number of instructions is $N = \sum_i N_i$. Hence

$$
\text{CPI} = \frac{\sum_i N_i \cdot C_i}{\sum_i N_i} = \sum_i \frac{N_i}{N} \cdot C_i = \sum_i f_i \cdot C_i.
$$

## Calculation

Substituting the given values for processor $P1$ executing application $A$:

$$
\begin{align*}
\text{CPI} &= f_{\text{load}} \cdot C_{\text{load}} + f_{\text{store}} \cdot C_{\text{store}} + f_{\text{arithmetic}} \cdot C_{\text{arithmetic}} + f_{\text{branch}} \cdot C_{\text{branch}} \\
&= 0.20 \times 10 + 0.20 \times 8 + 0.50 \times 4 + 0.10 \times 4 \\
&= 2.00 + 1.60 + 2.00 + 0.40 \\
&= 6.00
\end{align*}
$$

## Answer

The CPI of application $A$ on processor $P1$ is **6.0**.
