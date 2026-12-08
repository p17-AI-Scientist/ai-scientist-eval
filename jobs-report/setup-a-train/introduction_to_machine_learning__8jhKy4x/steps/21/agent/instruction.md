You are taking a written university "Introduction to Machine Learning" exam.

# Topic: Support Vector Machines (3 points)

## Problem context

Consider the following binary classification task: You are given a dataset $\{(\boldsymbol{x}_i, y_i)\}_{i \in \mathcal{D}}$ with $\boldsymbol{x}_i \in \mathbb{R}^2$ and $y_i \in \{-1, +1\}$ for all $i \in \mathcal{D}$. This dataset is displayed in Figure 2. You are asked to fit a linear support vector machine with parameters $\boldsymbol{w} \in \mathbb{R}^2$ and $b \in \mathbb{R}$ to minimise the following objective, $L(\boldsymbol{w}, b, \mathcal{D}) = \frac{1}{2}\|\boldsymbol{w}\|_2^2 + \sum_{i \in \mathcal{D}} \max \left\{0, 1 - y_i \left(\boldsymbol{w}^\top \boldsymbol{x}_i + b\right)\right\} \quad (4)$, where $\|\cdot\|$ is the Euclidean norm. The objective in Equation (4) could be minimised using stochastic gradient descent with a constant step size $\eta$ to perform iterative updates of the following form: $\boldsymbol{w}_{t+1} = \boldsymbol{w}_t - \eta \nabla_{\boldsymbol{w}} L(\boldsymbol{w}, b, \mathcal{B}_t)|_{\boldsymbol{w}=\boldsymbol{w}_t, b=b_t} \quad (5)$ and $b_{t+1} = b_t - \eta \nabla_b L(\boldsymbol{w}, b, \mathcal{B}_t)|_{\boldsymbol{w}=\boldsymbol{w}_t, b=b_t} \quad (6)$ where $\boldsymbol{w}_t$ and $b_t$ are the solutions at iteration $t$ and $\mathcal{B}_t$ is a batch (subset) of the dataset at iteration $t$. For the remainder of this question, define $\frac{d}{dz} \max \left\{0, z\right\}|_{z=0} = 0$.

## Problem context

This question has exactly one correct choice. Three points are awarded if the correct choice is identified, negative one point is awarded if a wrong choice is identified and zero points are given if not attempted.

## Question 21 (3 points)

Continuing from the previous question (with data points $B$, $C$ and $D$ belonging to class $y = -1$), assume the set of support vectors corresponding to the optimal SVM classifier $\boldsymbol{w}^*$ with the kernel in Equation 8 is $\mathcal{S} = \{A, B, E, F\}$ with $\alpha_A = 2$, $\alpha_B = 2$, $\alpha_E = 3$, $\alpha_F = 1$. Define the signed margin at a point $\boldsymbol{x}$ as
$$\pi(\boldsymbol{x}) = \hat{\boldsymbol{w}}^\top \phi(\boldsymbol{x}). \quad (9)$$
For the test point $\boldsymbol{x}_T = (5, 5)^\top$, using $k(\boldsymbol{x}_A, \boldsymbol{x}_T) = 12.96$, $k(\boldsymbol{x}_B, \boldsymbol{x}_T) = 50.41$, $k(\boldsymbol{x}_E, \boldsymbol{x}_T) = 21.16$ and $k(\boldsymbol{x}_F, \boldsymbol{x}_T) = 57.76$, compute its signed margin $\pi(\boldsymbol{x}_T)$.

Figures: `/app/images/step-21-1.png`

### Options

A) $\pi(\boldsymbol{x}_T) = -25.92$
B) $\pi(\boldsymbol{x}_T) = -12.96$
C) $\pi(\boldsymbol{x}_T) = -5.50$
D) $\pi(\boldsymbol{x}_T) = -2.50$
E) $\pi(\boldsymbol{x}_T) = -1.00$
F) $\pi(\boldsymbol{x}_T) = 0.00$
G) $\pi(\boldsymbol{x}_T) = 20.42$
H) $\pi(\boldsymbol{x}_T) = 31.10$

## How to submit

Select the correct option or options, as the problem states. The answer gets points only if it is exactly the set of correct options.

Write your answer to `/app/answers/21.json` as a JSON object that lists the labels of the options you select, in this shape:

```json
{"selected": ["<label>"]}
```

Only this file is graded.
