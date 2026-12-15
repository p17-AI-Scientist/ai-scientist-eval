# Earlier parts of this exam question

This question has earlier parts, already answered. The parts below were judged relevant to the part you are answering now. Each gives that part's question and the answer that was submitted for it. The problem setup they establish applies to your part too. Earlier parts not shown were judged irrelevant; do not assume they did not exist.

## Earlier part 1

You are taking a written university "Introduction to Machine Learning" exam.

# Topic: Support Vector Machines (6 points)

## Problem context

Consider the following binary classification task: You are given a dataset $\{(\boldsymbol{x}_i, y_i)\}_{i \in \mathcal{D}}$ with $\boldsymbol{x}_i \in \mathbb{R}^2$ and $y_i \in \{-1, +1\}$ for all $i \in \mathcal{D}$. This dataset is displayed in Figure 2. You are asked to fit a linear support vector machine with parameters $\boldsymbol{w} \in \mathbb{R}^2$ and $b \in \mathbb{R}$ to minimise the following objective, $L(\boldsymbol{w}, b, \mathcal{D}) = \frac{1}{2}\|\boldsymbol{w}\|_2^2 + \sum_{i \in \mathcal{D}} \max \left\{0, 1 - y_i \left(\boldsymbol{w}^\top \boldsymbol{x}_i + b\right)\right\} \quad (4)$, where $\|\cdot\|$ is the Euclidean norm. The objective in Equation (4) could be minimised using stochastic gradient descent with a constant step size $\eta$ to perform iterative updates of the following form: $\boldsymbol{w}_{t+1} = \boldsymbol{w}_t - \eta \nabla_{\boldsymbol{w}} L(\boldsymbol{w}, b, \mathcal{B}_t)|_{\boldsymbol{w}=\boldsymbol{w}_t, b=b_t} \quad (5)$ and $b_{t+1} = b_t - \eta \nabla_b L(\boldsymbol{w}, b, \mathcal{B}_t)|_{\boldsymbol{w}=\boldsymbol{w}_t, b=b_t} \quad (6)$ where $\boldsymbol{w}_t$ and $b_t$ are the solutions at iteration $t$ and $\mathcal{B}_t$ is a batch (subset) of the dataset at iteration $t$. For the remainder of this question, define $\frac{d}{dz} \max \left\{0, z\right\}|_{z=0} = 0$.

## Problem context

This question has exactly one correct choice. Three points are awarded if the correct choice is identified, negative one point is awarded if a wrong choice is identified and zero points are given if not attempted.

## Question 20 (3 points)

You learn that the data points $B$, $C$ and $D$ in Figure 2 were incorrectly labelled and that they actually belong to the class $y = -1$ (filled circle symbol). You observe that the data is not anymore linearly separable in the input space. Therefore, you consider fitting a linear decision boundary in a higher dimensional space with feature map $\phi(\boldsymbol{x}) \in \mathbb{R}^d$ for some $d \in \mathbb{N}, d > 2$ instead. For this purpose, you set the bias $b = 0$ and recall that the optimal weight vector $\hat{\boldsymbol{w}} \in \mathbb{R}^d$ for the SVM classifier will be given by: $\hat{\boldsymbol{w}} = \sum_{i \in \mathcal{D}} \alpha_i y_i \phi(\boldsymbol{x}_i) \quad (7)$ where $\alpha_i \in \mathbb{R}$ for $i \in \mathcal{D}$ are some trained parameters. You decide to use the following kernel, $k(\boldsymbol{x}_i, \boldsymbol{x}_j) = \frac{1}{100}(\boldsymbol{x}_i^\top \boldsymbol{x}_j + 1)^2 \quad (8)$. What is the dimension of the feature vector $\phi(\boldsymbol{x}) \in \mathbb{R}^d$ corresponding to the kernel given in Equation (8)?

Figures: `/app/images/step-20-1.png`

### Options

A) $d = 2$
B) $d = 3$
C) $d = 4$
D) $d = 5$
E) $d = 6$
F) $d = 7$
G) $d = 8$
H) $d = 9$

## How to submit

Select the correct option or options, as the problem states. The answer gets points only if it is exactly the set of correct options.

Write your answer to `/app/answers/20.json` as a JSON object that lists the labels of the options you select, in this shape:

```json
{"selected": ["<label>"]}
```

Only this file is graded.


### Answer submitted for part 1

{"selected": ["E"]}
