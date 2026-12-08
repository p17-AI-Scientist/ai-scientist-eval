You are taking a written university "Introduction to Machine Learning" exam.

# Topic: Linear Regression and Line Search (3 points)

## Problem context

Consider the following regression setting: You are given a design matrix $X \in \mathbb{R}^{n \times d}$ and a target vector $y \in \mathbb{R}^n$ for a dataset with $n$ samples and features of dimension $d$. For this question, assume that $n > d$ unless otherwise stated. For this dataset, a linear regression model minimises the following objective, $L(\boldsymbol{w}) = \|\boldsymbol{y} - X\boldsymbol{w}\|^2$, (1) where $\boldsymbol{w} \in \mathbb{R}^d$ and $\|\cdot\|$ is the Euclidean norm.

## Problem context

This question has exactly one correct choice. Three points are awarded if the correct choice is identified, negative one point is awarded if a wrong choice is identified and zero points are given if not attempted.

## Question 9 (3 points)

For large $n$ and $d$, instead of computing the closed form solution, you may consider minimising equation 1 using methods based on gradient descent. Such methods typically perform iterative updates of the following form $\boldsymbol{w}_{t+1} = \boldsymbol{w}_t - \eta_t \nabla L(\boldsymbol{w})|_{\{\boldsymbol{w}=\boldsymbol{w}_t\}}$ (2) where $\boldsymbol{w}_t$ and $\boldsymbol{w}_{t+1}$ are the solutions at iteration $t$ and $t+1$ respectively and $\eta_t$ is the step size at iteration $t$. What is the correct expression for $\nabla L(\boldsymbol{w})$?

### Options

A) $X^\top X \boldsymbol{w} - 2X^\top \boldsymbol{y}$
B) $2X\boldsymbol{w} - 2XX^\top \boldsymbol{y}$
C) $2X\boldsymbol{w} - XX^\top \boldsymbol{y}$
D) $2X^\top X \boldsymbol{w} - X^\top \boldsymbol{y}$
E) $X^\top X \boldsymbol{w} - X^\top \boldsymbol{y}$
F) $X\boldsymbol{w} - 2XX^\top \boldsymbol{y}$
G) $X\boldsymbol{w} - XX^\top \boldsymbol{y}$
H) $2X^\top X \boldsymbol{w} - 2X^\top \boldsymbol{y}$

## How to submit

Select the correct option or options, as the problem states. The answer gets points only if it is exactly the set of correct options.

Write your answer to `/app/answers/9.json` as a JSON object that lists the labels of the options you select, in this shape:

```json
{"selected": ["<label>"]}
```

Only this file is graded.
