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

## Earlier part 3

## Question B.2 (0.5 points)

How many false alarms will be generated per day, on average?

## How to submit

Write your complete answer to `/app/answers/B.2.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 3

# Answer to Question B.2

## Definitions

- Let $N = 10^7$ be the total number of flows observed per day.
- Let $p_{\text{mal}} = 10^{-6}$ be the probability that any flow is malicious.
- Let $p_{\text{leg}} = 1 - p_{\text{mal}} = 1 - 10^{-6}$ be the probability that any flow is legitimate.
- Let $P(\text{alarm} \mid \text{legitimate}) = 10^{-5}$ be the false positive rate.

A **false alarm** (false positive) occurs when a legitimate flow raises an alarm.

## Solution

Define indicator random variables $A_i$ for each flow $i \in \{1, 2, \dots, N\}$, where $A_i = 1$ if flow $i$ generates a false alarm and $0$ otherwise.

For each flow $i$:

$$\mathbb{P}(A_i = 1) = \mathbb{P}(\text{flow } i \text{ is legitimate}) \cdot \mathbb{P}(\text{alarm} \mid \text{legitimate})$$

$$\mathbb{P}(A_i = 1) = (1 - 10^{-6}) \times 10^{-5}$$

The total number of false alarms is $F = \sum_{i=1}^{N} A_i$. By linearity of expectation:

$$\mathbb{E}[F] = \sum_{i=1}^{N} \mathbb{E}[A_i] = N \cdot (1 - 10^{-6}) \cdot 10^{-5}$$

$$\mathbb{E}[F] = 10^7 \times (1 - 10^{-6}) \times 10^{-5}$$

$$\mathbb{E}[F] = 10^7 \times 10^{-5} - 10^7 \times 10^{-6} \times 10^{-5}$$

$$\mathbb{E}[F] = 100 - 10 \times 10^{-5}$$

$$\mathbb{E}[F] = 100 - 0.0001 = 99.9999$$

**Answer: On average, there are $99.9999 \approx 100$ false alarms per day.**

## Earlier part 4

## Question B.3 (0.5 points)

How many alarms will be generated in total per day, on average?

## How to submit

Write your complete answer to `/app/answers/B.3.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 4

# Answer to Question B.3

## Definitions

- Let $N = 10^7$ be the total number of flows observed per day.
- Let $p_{\text{mal}} = 10^{-6}$ be the probability that any flow is malicious.
- Let $p_{\text{leg}} = 1 - p_{\text{mal}} = 1 - 10^{-6}$ be the probability that any flow is legitimate.
- Let $P(\text{alarm} \mid \text{malicious}) = 1$ be the detection rate (all malicious flows trigger an alarm).
- Let $P(\text{alarm} \mid \text{legitimate}) = 10^{-5}$ be the false positive rate.

## Total Alarms

The total number of alarms per day is the sum of **true alarms** (from malicious flows) and **false alarms** (from legitimate flows).

### True Alarms

From Question B.1, the expected number of malicious flows per day is:

$$\mathbb{E}[X_{\text{mal}}] = N \cdot p_{\text{mal}} = 10^7 \times 10^{-6} = 10$$

Since every malicious flow raises an alarm ($P(\text{alarm} \mid \text{malicious}) = 1$), the expected number of true alarms is:

$$\mathbb{E}[\text{true alarms}] = 10 \times 1 = 10$$

### False Alarms

From Question B.2, the expected number of false alarms per day is:

$$\mathbb{E}[\text{false alarms}] = N \cdot (1 - 10^{-6}) \cdot 10^{-5} = 10^7 \times (1 - 10^{-6}) \times 10^{-5} = 99.9999$$

### Total

By linearity of expectation, the total expected number of alarms per day is:

$$\mathbb{E}[\text{total alarms}] = \mathbb{E}[\text{true alarms}] + \mathbb{E}[\text{false alarms}] = 10 + 99.9999 = 109.9999$$

**Answer: On average, there are $109.9999 \approx 110$ alarms per day.**
