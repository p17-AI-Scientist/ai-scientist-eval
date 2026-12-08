The user wants me to answer Question E from a "Wahrscheinlichkeit und Statistik" (Probability and Statistics) exam.
The question asks which distribution satisfies the memoryless property: $P[X > t + s | X > s] = P[X > t]$.
The options are:
1) Poisson
2) Normal
3) Exponential

The memoryless property is a defining characteristic of the Exponential distribution (for continuous variables) and Geometric distribution (for discrete variables).
Since the options list Exponential, that is the correct answer.

Therefore, the selected option is "3)".
I need to output a JSON object: `{"selected": ["3)"]}`.
Let's double check.
$P[X > t+s | X > s] = \frac{P[X > t+s \text{ and } X > s]}{P[X > s]} = \frac{P[X > t+s]}{P[X > s]}$.
For Exponential($\lambda$), $P[X > x] = e^{-\lambda x}$.
So $\frac{e^{-\lambda (t+s)}}{e^{-\lambda s}} = e^{-\lambda t} = P[X > t]$.
Matches exactly.

Output format:
```json
{"selected": ["3)"]}
```
Done.
I will write exactly this.
