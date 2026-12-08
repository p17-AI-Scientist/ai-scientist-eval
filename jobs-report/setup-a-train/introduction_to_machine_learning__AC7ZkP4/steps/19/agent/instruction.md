You are taking a written university "Introduction to Machine Learning" exam.

# Topic: Support Vector Machines (3 points)

## Problem context

Consider the following binary classification task: You are given a dataset $\{(\boldsymbol{x}_i, y_i)\}_{i \in \mathcal{D}}$ with $\boldsymbol{x}_i \in \mathbb{R}^2$ and $y_i \in \{-1, +1\}$ for all $i \in \mathcal{D}$. This dataset is displayed in Figure 2. You are asked to fit a linear support vector machine with parameters $\boldsymbol{w} \in \mathbb{R}^2$ and $b \in \mathbb{R}$ to minimise the following objective, $L(\boldsymbol{w}, b, \mathcal{D}) = \frac{1}{2}\|\boldsymbol{w}\|_2^2 + \sum_{i \in \mathcal{D}} \max \left\{0, 1 - y_i \left(\boldsymbol{w}^\top \boldsymbol{x}_i + b\right)\right\} \quad (4)$, where $\|\cdot\|$ is the Euclidean norm. The objective in Equation (4) could be minimised using stochastic gradient descent with a constant step size $\eta$ to perform iterative updates of the following form: $\boldsymbol{w}_{t+1} = \boldsymbol{w}_t - \eta \nabla_{\boldsymbol{w}} L(\boldsymbol{w}, b, \mathcal{B}_t)|_{\boldsymbol{w}=\boldsymbol{w}_t, b=b_t} \quad (5)$ and $b_{t+1} = b_t - \eta \nabla_b L(\boldsymbol{w}, b, \mathcal{B}_t)|_{\boldsymbol{w}=\boldsymbol{w}_t, b=b_t} \quad (6)$ where $\boldsymbol{w}_t$ and $b_t$ are the solutions at iteration $t$ and $\mathcal{B}_t$ is a batch (subset) of the dataset at iteration $t$. For the remainder of this question, define $\frac{d}{dz} \max \left\{0, z\right\}|_{z=0} = 0$.

## Problem context

This question has at least one correct choice and may contain multiple correct choices. In some cases, all choices may be correct. Three points are awarded if all correct choices were identified and no incorrect choice was made and zero points are awarded otherwise.

## Question 19 (3 points)

For the optimal SVM classifier $(\boldsymbol{w}^*, b^*)$ that minimises the objective in Equation (4), which of the following labelled samples in the dataset (see again Figure 2) are support vectors? Hint: There may be other samples (not among the choices below) that are support vectors.

Figures: `/app/images/step-19-1.png`

### Options

A) A.
B) B.
C) C.
D) D.

## How to submit

Select the correct option or options, as the problem states. The answer gets points only if it is exactly the set of correct options.

Write your answer to `/app/answers/19.json` as a JSON object that lists the labels of the options you select, in this shape:

```json
{"selected": ["<label>"]}
```

Only this file is graded.
