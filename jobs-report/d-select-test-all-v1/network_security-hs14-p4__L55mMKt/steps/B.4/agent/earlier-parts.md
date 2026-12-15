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

## Answer B.1

To determine the average number of malicious flows per day, we can use the given probability of a flow being malicious.

Given:
- Total number of flows per day, $N = 10^7$.
- Probability of any flow being malicious, $P(\text{malicious}) = 10^{-6}$.

The average number of malicious flows per day is calculated as:

$$\text{Average malicious flows} = N \times P(\text{malicious}) = 10^7 \times 10^{-6} = 10^{7-6} = 10^1 = 10.$$

Therefore, there are on average $\boxed{10}$ malicious flows per day.

## Earlier part 3

## Question B.2 (0.5 points)

How many false alarms will be generated per day, on average?

## How to submit

Write your complete answer to `/app/answers/B.2.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 3

## Answer B.2

To determine the average number of false alarms generated per day, we use the given probability of a legitimate flow raising an alarm.

Given:
- Total number of flows per day, $N = 10^7$.
- Probability of a legitimate flow raising an alarm, $P(\text{false alarm}) = 10^{-5}$.

The average number of false alarms per day is calculated as:

$$\text{Average false alarms} = N \times P(\text{false alarm}) = 10^7 \times 10^{-5} = 10^{7-5} = 10^2 = 100.$$

Therefore, there are on average $\boxed{100}$ false alarms per day.

## Earlier part 4

## Question B.3 (0.5 points)

How many alarms will be generated in total per day, on average?

## How to submit

Write your complete answer to `/app/answers/B.3.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 4

## Answer B.3

To determine the total number of alarms generated per day on average, we sum the true alarms and false alarms.

From the previous answers:
- The average number of malicious flows per day (true alarms) is 10.
- The average number of false alarms per day is 100.

The total number of alarms per day is calculated as:

$$[32m\text{Total alarms} = \text{True alarms} + \text{False alarms} = 10 + 100 = 110.$$$

Therefore, the total number of alarms generated per day, on average, is $\boxed{110}$.
