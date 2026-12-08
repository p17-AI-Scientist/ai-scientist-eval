The user wants me to solve Question C from a Probability and Statistics exam.

**Problem Statement:**
Let $X \sim N(1, 3)$ and $Y$ be a random variable such that $X + Y \sim N(3, 4)$. What is the expected value of $Y$?

**Options:**
1) $E[Y] = 1$.
2) $E[Y] = 2$.
3) Es fehlen Angaben um dies zu beantworten. (Insufficient information to answer this.)

**Analysis:**
We are given:
$X \sim N(\mu_X, \sigma_X^2)$ where $\mu_X = 1$ and $\sigma_X^2 = 3$.
$X + Y \sim N(\mu_{X+Y}, \sigma_{X+Y}^2)$ where $\mu_{X+Y} = 3$ and $\sigma_{X+Y}^2 = 4$.

We need to find $E[Y] = \mu_Y$.

Using the linearity of expectation:
$E[X + Y] = E[X] + E[Y]$
$\mu_{X+Y} = \mu_X + \mu_Y$

Substituting the given values:
$3 = 1 + \mu_Y$
$\mu_Y = 3 - 1 = 2$

So, $E[Y] = 2$.

Does the distribution of $Y$ matter? No, expectation is linear regardless of independence or distribution.
The problem statement gives $X \sim N(1, 3)$ which usually means mean 1, variance 3 (or standard deviation 3, but standard notation $N(\mu, \sigma^2)$ implies variance is 3). Even if it meant standard deviation, $E[X]=1$ is clear.
$X+Y \sim N(3, 4)$ means $E[X+Y] = 3$.
So $E[Y] = E[X+Y] - E[X] = 3 - 1 = 2$.

Option 2 says $E[Y] = 2$.

Therefore, the correct option is 2.

Format:
```json
{"selected": ["2"]}
```
Check if there's any trick.
"Es fehlen Angaben..." -> Linearity of expectation always holds. No assumption of independence is needed for the mean of a sum.
So answer is definitely 2.

Double check the notation $N(1, 3)$. Usually first parameter is mean, second is variance.
$E[X] = 1$.
$E[X+Y] = 3$.
$E[Y] = 2$.
Matches option 2.

I will output the JSON.
End of thought.
