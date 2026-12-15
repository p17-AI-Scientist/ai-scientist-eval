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

The IDS observes $10^{7}$ flows per day.  Each flow is malicious with probability $10^{-6}$.

The expected (average) number of malicious flows per day is therefore:

$$\text{Expected malicious flows} = 10^{7} \times 10^{-6} = 10^{1} = 10.$$ 

Thus, on average **10 malicious flows occur each day**.
