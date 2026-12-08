The user wants me to answer Question C from a "Wahrscheinlichkeit und Statistik" exam.

**Question C:**
Let $X \sim N(1, 3)$ and $Y$ be a random variable such that $X + Y \sim N(3, 4)$. What is the expected value of $Y$?

Options:
1) $E[Y] = 1$.
2) $E[Y] = 2$.
3) Es fehlen Angaben um dies zu beantworten. (We lack information to answer this.)

**Analysis:**
The problem statement gives:
$X \sim N(1, 3)$
$X + Y \sim N(3, 4)$

I need to find $E[Y]$.
Let $E[X] = \mu_X = 1$.
Let $E[X+Y] = \mu_{X+Y} = 3$.

Using linearity of expectation:
$E[X+Y] = E[X] + E[Y]$
$3 = 1 + E[Y]$
$E[Y] = 2$.

This calculation relies only on the first moments, which are given by the parameters of the normal distributions (the first parameter is the mean, the second is usually the variance).
So, $E[Y] = 2$.

Does the dependence between $X$ and $Y$ matter for the expectation? No. Linearity of expectation holds regardless of independence.
Does the joint distribution matter for the expectation of $Y$? No, as long as the marginal distributions are defined, the expectations are fixed.
The problem states $Y$ is *a* random variable such that $X+Y$ has a certain distribution. It doesn't state $X$ and $Y$ are independent, but it doesn't need to be for the expectation calculation.

So $E[Y] = 2$.

Option 2 is correct.

**Format:**
JSON object with `selected` key containing the label of the option.
Label is "2)".

```json
{"selected": ["2)"]}
```
