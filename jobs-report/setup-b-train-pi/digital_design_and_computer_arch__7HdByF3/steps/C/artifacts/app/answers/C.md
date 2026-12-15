# Question C: Which Processor is Faster, P1 or P2? By How Much?

## Execution Time Formula

The execution time of a program is given by:

$$
\text{Execution Time} = \text{Instruction Count} \times CPI \times \text{Clock Period}
$$

Equivalently, since $\text{Clock Period} = \dfrac{1}{\text{Clock Frequency}}$:

$$
\text{Execution Time} = \frac{\text{Instruction Count} \times CPI}{\text{Clock Frequency}}
$$

## Knowns

Let $N$ be the total number of instructions for program $A$. Since both processors execute the same program with the same compiler:

- **Instruction Count:** $N$ (identical for $P1$ and $P2$).

From Question A and B:

| Parameter | $P1$ | $P2$ |
|:---:|:---:|:---:|
| CPI | 6.0 | 7.9 |
| Clock Frequency | $f$ | $2f$ |
| Clock Period | $T = \dfrac{1}{f}$ | $T_{P2} = \dfrac{1}{2f}$ |

## Comparison

The execution times are:

$$
\begin{align*}
\text{Time}_{P1} &= N \times 6.0 \times T \\[6pt]
\text{Time}_{P2} &= N \times 7.9 \times \frac{T}{2}
\end{align*}
$$

The performance ratio (how many times faster $P1$ is than $P2$):

$$
\frac{\text{Time}_{P1}}{\text{Time}_{P2}} = \frac{N \cdot 6.0 \cdot T}{N \cdot 7.9 \cdot \frac{T}{2}} = \frac{6.0}{7.9} \times 2 = \frac{12.0}{7.9} \approx 1.519
$$

## Conclusion

**Processor $P1$ is faster than $P2$ by a factor of approximately 1.52×** (i.e., $P2$ takes about 1.52× as long as $P1$, or equivalently, $P1$ completes the program in roughly 66% of the time that $P2$ requires).

Although $P2$ has a higher clock frequency (which reduces the clock period by half), the increase in instruction latencies (and hence CPI) more than compensates for it, resulting in a slower overall execution.

## Answer

$$
\boxed{P1\text{ is faster than }P2\text{ by a factor of } \dfrac{12.0}{7.9} \approx 1.52}
$$
