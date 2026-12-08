You are taking a written university "Probabilistic Artificial Intelligence" exam.

# Topic: Calibration of uncertainty estimates (2 points)

## Problem context

Suppose we have trained a neural network model $f_\theta(\cdot)$ on a binary classification dataset. In particular, given a four-dimensional feature vector $\boldsymbol{x} \in \mathbb{R}^4$, our model predicts the probability of the target $y \in \{0, 1\}$ by feeding the scalar output of the neural network through a sigmoid function $\sigma(u) = 1/(1+e^{-u})$, i.e., $\hat{p}(y=1|\boldsymbol{x}) := \sigma(f_\theta(\boldsymbol{x}))$. Now, we perform an evaluation experiment for our model on 6 new validation samples. For each sample $n=1, ..., 6$, we note down the input vector $\boldsymbol{x}_n$, the output of the last neural network layer $z_n := f_\theta(\boldsymbol{x}_n)$, the predicted output $\hat{p}(y_n=1|\boldsymbol{x}_n)$, and the ground-truth label $y_n$. Table 1 summarizes the results of our experiment.

| $n$ | $\boldsymbol{x}_n$ | $z_n = f_\theta(\boldsymbol{x}_n)$ | $\hat{p}(y_n=1 \mid \boldsymbol{x}_n)$ | $y_n$ |
|---|---|---|---|---|
| 1 | [-5.027, 0.259, -2.194, 3.952] | -2.197 | 0.1 | 0 |
| 2 | [-1.376, -0.355, 0.698, 1.648] | -0.847 | 0.3 | 1 |
| 3 | [0.909, -2.306, 1.348, 1.673] | 0.405 | 0.6 | 1 |
| 4 | [0.849, 1.575, 2.739, 0.837] | 0.405 | 0.6 | 1 |
| 5 | [0.374, 0.530, 0.358, 4.141] | 1.386 | 0.8 | 1 |
| 6 | [-2.381, -0.427, 1.633, -3.093] | 1.386 | 0.8 | 1 |

Use three linearly spaced interval bins (each of size $\frac{1}{3}$) to group the validation samples according to their respective $\hat{p}(y_n=1|\boldsymbol{x}_n)$.

## Question 30 (2 points)

Which of the following statements agrees with the results of the evaluation experiment?

### Options

A) Depending on the predicted confidence (i.e., the bin), the model *varies* between being *overconfident* and *underconfident* that $y=1$.
B) The model tends to be *underconfident* that $y=1$ within all considered bins.
C) The model tends to be *overconfident* that $y=1$ within all considered bins.
D) The model is *perfectly calibrated*.

## How to submit

Select the correct option or options, as the problem states. The answer gets points only if it is exactly the set of correct options.

Write your answer to `/app/answers/30.json` as a JSON object that lists the labels of the options you select, in this shape:

```json
{"selected": ["<label>"]}
```

Only this file is graded.
