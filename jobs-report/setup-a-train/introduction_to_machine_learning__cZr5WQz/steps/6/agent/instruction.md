You are taking a written university "Introduction to Machine Learning" exam.

# Topic: Regression (3 points)

## Problem context

The following are multiple choice questions about ordinary least squares (OLS), ridge and L1-regularised (Lasso) regression and feature selection.

## Problem context

This question has at least one correct choice and may contain multiple correct choices. In some cases, all choices may be correct. Three points are awarded if all correct choices were identified and no incorrect choice was made and zero points are awarded otherwise.

## Question 6 (3 points)

Which of the following statements are true about greedy forward selection with $d$ features for regression?

### Options

A) $\mathcal{O}(2^d)$ models must be trained for greedy forward selection.
B) It greedily adds features to reduce the training loss.
C) Greedy forward selection is faster than backward selection if only few features are relevant.
D) It always finds the subset of features with the lowest validation loss.

## How to submit

Select the correct option or options, as the problem states. The answer gets points only if it is exactly the set of correct options.

Write your answer to `/app/answers/6.json` as a JSON object that lists the labels of the options you select, in this shape:

```json
{"selected": ["<label>"]}
```

Only this file is graded.
