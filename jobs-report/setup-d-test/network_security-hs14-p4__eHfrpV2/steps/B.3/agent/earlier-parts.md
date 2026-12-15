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

## Earlier part 3

## Question B.2 (0.5 points)

How many false alarms will be generated per day, on average?

## How to submit

Write your complete answer to `/app/answers/B.2.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 3

# Answer to Question B.2

**Problem recap**
- Total flows per day: $10^{7}$
- Probability a flow is malicious: $10^{-6}$
- Probability a malicious flow raises an alarm: $1$ (all malicious flows trigger an alarm)
- Probability a legitimate (non‑malicious) flow raises an alarm (false positive): $10^{-5}$

**Goal**: Compute the expected (average) number of *false* alarms generated per day.

**Derivation**

A false alarm occurs when a flow is *legitimate* **and** it raises an alarm.  For each individual flow the probability of this event is
\[
P(\text{legitimate})\times P(\text{alarm}\mid\text{legitimate})
= (1-10^{-6})\times 10^{-5}.
\]
Using linearity of expectation, the expected number of false alarms in a day is the total number of flows multiplied by that per‑flow probability:
\[
E[\text{false alarms}] = 10^{7}\times (1-10^{-6})\times 10^{-5}.
\]
Evaluating the expression with Python (to avoid any rounding mistakes):
```python
flows = 10**7
p_mal = 1e-6
p_fp = 1e-5
expected_false = flows * (1 - p_mal) * p_fp
print(expected_false)  # → 99.9999…
```
The calculation yields **approximately $100$ false alarms per day**.

**Result**

$$\boxed{\text{Average false alarms per day }\approx 100}$$

This value is the expected count; the actual daily number will vary around 100 due to randomness, but on average the IDS will generate about one hundred false alarms each day.
