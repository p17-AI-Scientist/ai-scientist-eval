# Earlier parts of this exam question

This question has earlier parts, already answered. The parts below were judged relevant to the part you are answering now. Each gives that part's question and the answer that was submitted for it. The problem setup they establish applies to your part too. Earlier parts not shown were judged irrelevant; do not assume they did not exist.

## Earlier part 2

# Question B: IDS

## Problem context

An IDS sees $10^7$ flows (sets of related packets) a day. Let the probability of any flow being malicious be $10^{-6}$; let the probability that a malicious flow raises an alarm be 1 (in other words, all malicious flows raise an alarm); and let the probability for a legitimate flow to raise an alarm be $10^{-5}$. (IDS vendors dream of accuracies like this.)

## Question B.1 (0.5 points)

How many malicious flows are there per day, on average?

## How to submit

Write your complete answer to `/app/answers/B.1.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 2

# Answer to Question B.1

Let $N = 10^7$ denote the total number of flows observed per day, and let $p = 10^{-6}$ denote the probability that any individual flow is malicious.

Define indicator random variables $X_i$ for $i = 1, 2, \dots, N$, where

$$X_i = \begin{cases}
1 & \text{if flow } i \text{ is malicious} \\
0 & \text{otherwise}
\end{cases}$$

Then $X_i \sim \text{Bernoulli}(p)$, so $\mathbb{E}[X_i] = p = 10^{-6}$.

Let $X = \sum_{i=1}^{N} X_i$ denote the total number of malicious flows per day. By linearity of expectation,

$$\mathbb{E}[X] = \sum_{i=1}^{N} \mathbb{E}[X_i] = N \cdot p = 10^7 \times 10^{-6} = 10.$$

**Answer: On average, there are 10 malicious flows per day.**
