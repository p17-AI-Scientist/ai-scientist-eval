You are taking a written university "Probabilistic Artificial Intelligence" exam.

# Topic: Variational Inference and MCMC (1 point)

## Question 23 (1 point)

Let $p(w|\mathbf{X}, \boldsymbol{y}) := \frac{1}{Z}p(w)\prod_{i=1}^n p(y_i|\boldsymbol{x}_i, w)$ be the posterior distribution after observing the data $(\mathbf{X}, \boldsymbol{y}) := (\boldsymbol{x}_i, y_i)_{i=1:n}$, where $p(w)$ is the prior distribution on the parameter $w$ and $Z$ is a normalization constant. The computation of the mode,

$$w^* := \arg\max_w p(w|\mathbf{X}, \boldsymbol{y}),$$

always requires knowing the value of $Z$.

### Options

A) True
B) False

## How to submit

Select the one correct option.

Write your answer to `/app/answers/23.json` as a JSON object with the label of the option you select, in this shape:

```json
{"selected": "<label>"}
```

Only this file is graded.
