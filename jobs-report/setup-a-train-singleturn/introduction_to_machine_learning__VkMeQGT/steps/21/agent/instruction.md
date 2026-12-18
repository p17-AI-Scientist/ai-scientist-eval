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
